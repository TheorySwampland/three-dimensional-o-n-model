# 自由侧壁圆柱上的正转移与荷二预测三阶矩

三维最近邻零场铁磁 XY，边权 $\exp(\beta\cos(\theta_x-\theta_y))$，固定 $\beta=\beta_\chi$。全空间读数取自由边界。设
$$
 z_x=e^{i\theta_x},\quad q_x=\cos(2\theta_x),\quad
 k(r)=\langle z_{re_1}^2\bar z_0^2\rangle,\quad
 w_j=2^{3j}k(2^j),\quad
 A(s)=s^{-1/2}\left(\sup_{j\ge0}2^{-\epsilon|j-\log_2 s|}w_j\right)^{1/2},
 \qquad s\ge1 ,
$$
固定 $\epsilon=1/4$。使用[分离层矩界](aspect.md)的假设，即[轴谱量](exponent.md#轴向谱的单步降幅) $S_j=2(1-\cos(2^{-j}))F(2^{-j})$ 满足全列 $S_{j+1}/S_j\to1$。本页将真实格点的奇偶预测接到[可逆链三阶矩估计](crossingmoment.md)。

## 正转移

取横截面 $B=[-m,m]^2\cap\mathbb Z^2$，侧壁自由，时间方向先取无限长。每一层放两份独立的物理自旋，第二份加撇。记 $K$ 为两份单层转移的张量积，各层面内边两侧各分半权，跨层边全权。内积使用乘积 Haar 概率。单副本即
$$
 K_1(\omega,\omega')=\exp\big\{\tfrac12 U(\omega)+\tfrac12 U(\omega')
       +\beta\sum_{i\in B}\cos(\omega_i-\omega'_i)\big\},\quad
 U(\omega)=\beta\sum_{\langle i,j\rangle\subset B}\cos(\omega_i-\omega_j).
$$
其轴向卷积因子有非负 Fourier 系数，故 $K=K_1\otimes K_1$ 为自伴正半定。连续严格正的核给出单重最大特征值 $\lambda>0$ 和严格正的实单位特征函数 $\Psi$。可直接用紧自伴谱定理和 Rayleigh 商，取绝对值只会增加商，变号时严格增加，故首空间一维。有限自由圆柱起讫向量为两份 $\exp(U/2)$ 的积，与 $\Psi$ 内积为正。由谱展开，先固定 $m$，令两端都趋于无穷，有限层读数由 $\Psi,K/\lambda$ 与相应乘算子的矩阵元给出。

逐站用两个 Haar 角置 $\theta=\alpha+\gamma,\ \theta'=\alpha-\gamma$。这个覆盖推前乘积 Haar 为乘积 Haar。将 $K$ 的核拉回新空间。拉回映射是等距嵌入，核算子在像的正交补上为零，故谱与上面的正性不变。记录每点的 $|\cos\alpha|,|\cos\gamma|$ 和两角各自余弦、正弦的四个符号。固定振幅后在符号上作 Walsh 变换，用均匀概率内积和全部符号子集的计数测度。记全层变换为 $\mathcal W$，变换后的自变量为 $\xi$，参考测度为 $d\sigma$。零振幅的零测集合可略去。

**变换后的核逐项非负。** 每条边给出
$$
 \exp\{2J\cos(\alpha_i-\alpha_j)\cos(\gamma_i-\gamma_j)\},\qquad J=\beta\ \text{或}\ \beta/2.
$$
展开指数，内含四种在边两端取相同因子之积，每个因子是 $\cos\alpha$ 或 $\sin\alpha$ 乘 $\cos\gamma$ 或 $\sin\gamma$。固定振幅后单项的系数非负，符号相乘只作子集对称差。对两层的符号分别取系数，即给非负核
$$
 B_0=\mathcal W(K/\lambda)\mathcal W^{-1}.
$$
同理自由端向量变换后非负，反复作用取极限，得 $Z=\mathcal W\Psi\ge0$，$B_0 Z=Z$。与[单个切面的正表示](signcut.md)相比，这里保留了每一层之间的正转移。

在 $E=\{Z>0\}$ 上取概率及转移
$$
 d\nu=Z^2 d\sigma,\qquad
 P(\xi,d\xi')=B_0(\xi,\xi')\,Z(\xi')\,d\sigma(\xi')/Z(\xi).
$$
$B_0Z=Z$ 和核非负保证 $E$ 与其补集之间的核几乎处处为零。故 $P$ 是平稳可逆 Markov 转移，乘 $Z$ 把它等距等价于 $B_0$ 在 $E$ 上的限制，尤其 $0\le P\le I$ 指算子序。

## 对角荷二测试

同层令
$$
 Q_v=q_{(0,v)}+q'_{(0,v)}=2\cos(2\alpha_v)\cos(2\gamma_v),\qquad
 q_f=\sum_{v\in B} f_v Q_v .
$$
只涉及振幅的乘法与 $\mathcal W$ 可交换。因此对任意有限组层数与权，这条链的 $q_f$ 联合矩精确等于物理双圆柱的对应矩。对只含振幅的单层右侧插入 $D$，其距切面 $t$ 步时的反射向量为
$$
 \mathcal W (K/\lambda)^t D\Psi=Z P^t D .                            \tag{1}
$$
右边在 $E^c$ 延零。非对角的插入不能直接写成 (1)。

**结论。** 对任意横向实权及 $R\ge1$，
$$
 \boxed{\quad \|P^R q_f\|_{L^3(\nu)}
              \le C A(R)\|f\|_{\ell^2(B)} .\quad}                   \tag{2}
$$
常数与 $m,R$、权的支撑宽度及距侧壁的距离无关。这里的 $A$ 完全由无限体积的二点函数定义。

证明时取 $\|f\|_2=1$。由[分离层矩 (5)](aspect.md)，对整数 $u\ge t\ge1$，
$$
 \|P^t(q_f P^u q_f)\|_2\le C A(t)^2 .
$$
其右侧对有限自由柱长一致，故先取无限柱长合法。同层也有 $\|q_f\|_3\le\|q_f\|_4\le C A(1)$。为此用该文 (4) 及其后的有向图求和取 $s=1$，最近距离截为至少一。具体地，每个位置若有重复标签，逐腿权取常数，由 $A(1)\ge\sqrt{k(1)}>0$ 吸收。在[逐腿权 (1)](hardycharge.md)中直接按重合标签付常数。其余标签最近距离按原始标签组计算，故每腿上界为 $C A(1)(1+|v_i-v_{\sigma(i)}|_\infty)^{-(3-\epsilon)/2}$。二维核平方可和，逐叶用 Cauchy–Schwarz，二环用 Young，给出所述四阶矩界。

最后 $A(t)\le(R/t)^{5/8} A(R)$ 对 $1\le t\le R$ 成立，且 $5/8<2/3$。故[可逆链三阶矩引理](crossingmoment.md)直接给 (2)。

## 壳上平滑的用处

取 $R=2^j$ 满足 $w_i\le C_1 2^{|i-j|/4}w_j$ 对全部 $i$ 成立，记 $b^2=k(2R)$。由 $k(R/2)\le C k(R)$ 及反射对数凸得 $k(2R)\asymp k(R)$，因而 $A(R)\asymp R b$。若 $f$ 是横向半径 $\lfloor\delta R\rfloor$ 正方形的均匀概率权，则对任意固定 $0<\delta<1/8$，
$$
 \|b^{-1}P^R q_f\|_3\le C/\delta                                      \tag{3}
$$
对充分大且能容纳测试的圆柱一致成立。另一方面令 $e$ 为原点的单位权，则
$$
 \limsup_{m\to\infty}\|b^{-1}P^R(q_e-q_f)\|_2^2\le C\delta .           \tag{4}
$$
取固定 $R$ 再令 $m\to\infty$，(1) 和可逆性把平方范数写成两个相距 $2R$ 的平面间的物理二点。自由极限由 Ginibre 体积单调性给出，此处嵌套极限等于全格自由极限。以 $v$ 为方形内一点，单位权差的平方范数极限为
$$
 2\left(1-\langle z_{(2R,v)}^2\bar z_0^2\rangle/k(2R)\right)
 \le 2\left(1-k(2R+|v|_1)/k(2R)\right)\le C\delta ,
$$
用了[荷二的位置下界](pointmirror.md)和 $k$ 的凸性。平均即得 (4)。这一步允许只控制平面平均的三阶矩，逐点三阶矩并未用到。

同层的 $E^c$ 可能承载非对角插入。后续与 (1) 作内积时，可以只投影另一个向量到 $E$，其二范数只会减小。这样无需假设真空在所有奇偶记录上严格为正。
