# 软约束的频数分组与一次中间转移

本页在[两点测度](symbol.md)上构造三种层算子 $P,Q,R$。$P,R$ 的直接接合范数极小，但插入一个 $Q$ 后，其正首向量间的矩阵元只损失对数幂。所有算子均以真正的球面层间核构造，层内测度的单点条件密度有统一上下界。

## 目标

沿用[正核特征](symbol.md#一正核特征与转移)的 $A_\mu,b_\mu$，$\log$ 为自然对数。对充分大整数 $L$，设
$$
         k=\lceil(\log L)^3\rceil .
$$
用 $nD$ 个两点对作为一组，其中 $n,D$ 取下文的值，$nD$ 至多为 $\log L$ 的固定次幂。存在正测度 $\pi_P,\pi_Q,\pi_R$，对应的 $P=A_{\pi_P},Q=A_{\pi_Q},R=A_{\pi_R}$ 范数为一，且
$$
 \boxed{\begin{gathered}
 \|P^{1/2}R^{1/2}\|\le\exp[-c k\log n],\\
            b_L:=\langle v_P,Qv_R\rangle\ge c/k .
 \end{gathered}}                                                    \tag{1}
$$
$v_P,v_R$ 为单位正首向量。将 $n$ 个各含 $D$ 对的子组作任意置换，三个算子均不变，在**置换不变子空间**内 $P,R$ 的首值之外的谱均在 $[0,\theta]$，有固定 $\theta<1$。$Q$ 无须这样的谱隙。

三种测度都是[三种固定测度](symbol.md#二选三种固定测度)的乘积的正线性组合，故相对于球面均匀概率有正光滑密度，且给定除任一点外的自旋后，该点条件密度有统一正上下界。三种测度总质量至多 $e^{C nD}$，常数与 $L$ 无关。

## 一　参数与两种偏向

用上述固定测度的 $s,a,b$。由 $s b<a^2$，可固定 $\gamma>0$ 及 $\delta>0$ 使
$$
         \gamma\log(1/s)>1+\delta,\qquad
                  \gamma\log(b/a^2)<1-\delta .
$$
取 $n=2\lceil(\log L)^J\rceil$，其中 $J$ 固定充分大使 $k^8=o(n^\delta)$，再取 $D=\lceil\gamma\log n\rceil$。于是
$$
              n s^D\le n^{-\delta},\qquad
              (b/a^2)^D/n\le C n^{-\delta},\qquad
              1/(na^D)\le C n^{-\delta}.                            \tag{2}
$$
最后一步用 $b\ge a$。

每个子组取 $B_i=A_i^{\otimes D},\ u_i=v_i^{\otimes D}$，$i=+,-,0$。对符号列 $\xi\in\{+,-\}^n$ 记 $B_\xi=\bigotimes_j B_{\xi_j}$，$u_\xi=\bigotimes_j u_{\xi_j}$。令 $\mathcal P,\mathcal R$ 分别取恰有 $n/2+k,\ n/2-k$ 个正号的全部列，令
$$
                P'=\sum_{\xi\in\mathcal P}B_\xi,\qquad
                R'=\sum_{\xi\in\mathcal R}B_\xi .
$$
以各自范数归一得到 $P,R$。两范数均至少一，因为每一项范数为一且所有项半正定。

## 二　分块矩阵

在对应的正交直和上写
$$
             W_{\mathcal P}((f_\xi)_\xi)=\sum_{\xi\in\mathcal P}
                                          B_\xi^{1/2} f_\xi .
$$
有 $W_{\mathcal P}W_{\mathcal P}^*=P'$。在 $W_{\mathcal P}^*W_{\mathcal P}$ 的分块矩阵中，对角项为 $B_\xi$，非对角块的范数至多 $(s^D)^{d(\xi,\xi')}$，其中 $d$ 是不同位置数。故非对角部分范数至多
$$
                  (1+s^D)^n-1\le Cn^{-\delta}                       \tag{3}
$$
由行和列的 Schur 界即得。两种偏向之间的最小不同位置数为 $2k$，因此
$$
  \|W_{\mathcal P}^*W_{\mathcal R}\|
       \le \sum_{j\ge2k}(n s^D)^j\le e^{-c k\log n}.
$$
由极分解，左侧为 $\|(P')^{1/2}(R')^{1/2}\|$，给出 (1) 第一式。

用子组置换同时作用于直和标号和每个张量因子。$W_{\mathcal P}$ 与相应作用交织。直和空间的对角算子 $\bigoplus B_\xi$ 在不变子空间中有唯一单位正首向量
$$
                       (u_\xi)_{\xi\in\mathcal P}/\sqrt{|\mathcal P|},
$$
因为每个 $B_\xi$ 的首值单纯且置换在 $\mathcal P$ 上传递。各 $B_\xi$ 的第二特征值至多为某个与 $L$ 无关的 $\theta_0<1$，由固定的 $A_\pm$ 的谱隙和张量积得知。因而上述不变子空间中其余谱至多 $\theta_0$。由 (3)，加入非对角部分后首值在 $[1,1+C n^{-\delta}]$，相应首向量改变量为 $O(n^{-\delta})$。后一点也可将特征方程投到原首向量的正交补，用固定间隙求逆。通过 $W_{\mathcal P}$ 送回并归一，得
$$
       v_P=\bar v_P+O(n^{-\delta}),\qquad
       \bar v_P=|\mathcal P|^{-1/2}\sum_{\xi\in\mathcal P}u_\xi .     \tag{4}
$$
首向量符号由与 $\bar v_P$ 的正内积确定。这里 $P'$ 的全空间首值亦由不变子空间给出，因为其层测度严格正且置换不变。$R$ 同理。固定 $\theta_0<\theta<1$ 对充分大 $L$ 得到所称的谱隙。

## 三　加入第三种符号

令
$$
       w=\frac{k^2}{n a^D},\qquad B_*=B_++B_-+w B_0,\quad
       \lambda=\|B_*\|,\qquad Q=(B_*/\lambda)^{\otimes n}.
$$
这里 $w=o(1)$。需要把归一化的误差控制到单个子组的 $o(1/n)$。有
$$
     1\le \lambda\le
       1+w(a^D+b^D)+C(s^D+w^2 b^D).                                \tag{5}
$$

证明如下。$u_+,u_-$ 的内积至多 $s^D$，且 $\|B_\mp u_\pm\|\le s^D$。在这两个单位向量张成的平面上，$B_++B_-$ 的压缩范数至多 $1+C s^D$，到平面外的块范数至多 $C s^D$。$B_0$ 的平面矩阵元按 $u_+,u_-$ 为
$$
                 \begin{pmatrix}b^D&a^D\\ a^D&b^D\end{pmatrix}.
$$
故压缩范数至多 $(a^D+b^D)/(1-s^D)$，到平面外的块范数至多 $C\sqrt{b^D}$，用 $B_0^2\preceq B_0$。在平面正交补，$B_++B_-$ 的压缩范数至多 $\theta_0+s^D$。确实可先在两项各扣去相应首投影，用第二节的两块直和论证；两余项的平方根乘积范数至多 $s^D$，因为扣投影后的平方根只是原平方根在相应一侧再乘正交投影。加入 $wB_0$ 后此处仍与一有固定间隙。对两部分向量的交叉项用二次均值界，向平面部分付出的代价至多 $C(s^D+w\sqrt{b^D})^2$。合并得 (5)。

由 (2)，
$$
                 n(s^D+w^2 b^D)\le C(1+k^4)n^{-\delta}=o(1).
$$
因而写 $c_*=1+w(b^D+a^D)$，有 $\lambda^n\le c_*^n e^{o(1)}$。另一方面，对 $\pm$ 两首向量的直接矩阵元，保留所有对角贡献一以及 $wB_0$ 项，有
$$
           \langle u_i,B_* u_j\rangle
                \ge\begin{cases}1+w b^D,&i=j,\\w a^D,&i\ne j.\end{cases}
$$
这里被忽略的项全非负，直接用正核积分即可。故将 (4) 的两种和代入，利用 $|\mathcal P|=|\mathcal R|$，
$$
      \langle\bar v_P,Q\bar v_R\rangle
           \ge e^{-o(1)}\Pr\{Y_+-Y_-=2k\},                           \tag{6}
$$
其中 $Y_\pm$ 是两个独立二项变量，试验次数 $n/2\pm k$，成功概率 $p_*=w a^D/c_*=k^2/(n c_*)$。事实上从 $\mathcal P$ 中任一固定列出发，上述下界矩阵除以 $c_*$ 就是各个位置以概率 $p_*$ 翻转，抵达 $\mathcal R$ 正好满足所列等式。

两个二项变量的均值、方差均为 $(1+o(1))k^2/2$，均值之差为 $o(1)$。各自在离本身均值至多 $3k$ 的任一整数处概率至少 $c/k$。例如对二项公式用 Stirling，把指数写成试验次数乘二元相对熵的负值，在该范围由二元熵二阶导数 $1/(x(1-x))$ 控制在固定区间内，前因子与 $1/k$ 可比。选 $Y_-$ 在其均值以下 $k$ 步内，$Y_+=Y_-+2k$，至少有 $c k$ 种选择，故 (6) 右端至少 $c'/k$。由 (4)、$\|Q\|=1$ 和 (2) 吸收 $O(n^{-\delta})$，得到 (1) 第二式。

最后所有构造都是三种固定测度的乘积正组合，(5) 的 $\lambda\ge1$，$w\le1$，且两类偏向的归一化也只缩小总质量。故有开头所列的单点条件界与总质量界。
