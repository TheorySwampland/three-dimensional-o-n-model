# 用包围双荷的调和测试得到全部界面奇偶集中

考虑[双副本界面奇偶条件](signcut.md)的三维最近邻零场铁磁 XY 模型，$\beta=\beta_\chi$。假设[平坦磁谱](projectionlimit.md)的条件 $S(2R)/S(R)\to1$ 沿全部二进半径成立，取[界面预测](interfaceprediction.md)选出的无穷列半径。写 $x=Re_1,\ y=-x$，$z=e^{i\theta},\ q=\cos2\theta$，第二份独立副本加撇。$b^2=\langle z_x^2\bar z_y^2\rangle$ 在全空间自由态取值。取对称自由盒 $[-N,N]^3$，按[界面奇偶展开](signcut.md)定义真空向量 $Z$、右半盒插入向量 $[D]$、概率 $d\nu_N=Z^2d\lambda$ 和
$$
 Q=q+q',\qquad t=b^{-1}\mathbb E_\xi Q_x,\qquad T=[Q_x]/b=Zt .
$$
这里 $\xi$ 是切面振幅和奇偶记录，$\mathbb E_\xi$ 是给定记录的右半盒正展开。先固定 $R$ 取 $N\to\infty$，再取所选半径极限。

本页证明
$$
 \boxed{\qquad
 \lim_R\limsup_N\int |t|\,d\nu_N=0,\qquad
 \lim_N\int t^2\,d\nu_N=1 .
 \qquad}                                                         \tag{1}
$$
因此对每个固定 $L>0$ 有 $\lim_R\liminf_N\int_{|t|>L}t^2\,d\nu_N=1$，把[只用界面磁窗的 $1/3$](signcut.md)提升到全部。对 $x'=x+\lfloor\delta R\rfloor e_2$，$0<\delta<1/8$，也得到
$$
 \limsup_{L\to\infty}\limsup_R\limsup_N
 b^{-2}\int_{|t|>L}
    \operatorname{Cov}_\xi(Q_x,Q_{x'})\,d\nu_N
 \le -1+C\sqrt\delta .                                             \tag{2}
$$
最后一步直接用[界面奇偶条件末节](signcut.md)，常数与 $\delta$ 无关。

关键改动是把磁测试移到双荷周围两个互不相交的球壳上。内壳测试在普通真空的反射空间中范数趋零，但在双荷的背景下能取出一条普通磁腿。外壳用球平均把这条腿放回原位。

## 两个球壳

任取子列，再抽取使普通磁极限的复协方差为 $C_0/|u-v|_2$，$0<C_0<\infty$。用[平坦磁谱 (2)、(3)](projectionlimit.md)和[界面预测 (2)](interfaceprediction.md)。记
$$
 a=|[-R,R]^3\cap\mathbb Z^3|^{-1}
     \sum_{v\in[-R,R]^3\cap\mathbb Z^3}\langle z_v\bar z_0\rangle,\qquad
 M(h)=\frac{1}{R^3\sqrt a}\sum_i h(i/R)z_i .
$$
取实光滑 $f$，在以 $e_1$ 为心的欧氏半径 $1/16$ 球内恒为一，在半径 $1/8$ 球外恒为零。另取非负光滑 $h$，关于 $e_1$ 径向对称，支撑在半径 $1/4$ 与 $1/3$ 之间，积分为一。置
$$
 j=-\frac{\Delta f}{4\pi C_0},\qquad
 B=\overline{M(j)}M(h)+M(j)\overline{M(h)} .
$$
用 $\vartheta$ 表示第一坐标反射。对自由场协方差 $\Gamma(u,v)=C_0/|u-v|_2$ 有
$$
 \int j(u)\Gamma(u,v)\,du=f(v).
$$
因此 $M(j)$ 与 $M(h)$ 及两个镜像窗的极限配对都是零。对 $B\,\vartheta B$ 使用普通磁矩的 Wick 极限，得到
$$
 \lim_R\lim_N\langle B\,\vartheta B\rangle_{\Lambda_N}=0 .           \tag{3}
$$

## 双荷背景下反射向量的恢复

取 $0<\epsilon<1/64$，$w_\epsilon$ 为以 $e_1$ 为心、半径 $\epsilon$ 内的非负光滑概率密度。把 $w_\epsilon(i/R)$ 归一成总和一的权 $p_i$，写 $q_*=\sum_i p_i q_i$。在单副本的反射范数 $\|D\|_{\rm refl}^2=\langle D\,\vartheta D\rangle_{\Lambda_N}$ 下证明
$$
 \limsup_R\lim_N b^{-2}\big(\|q_x-q_*\|_{\rm refl}^2+
                      \|q_*(B-1)\|_{\rm refl}^2\big)\le C\epsilon .    \tag{4}
$$
这里先固定 $\epsilon$，最后的 $C$ 与 $\epsilon$ 无关。

记 $G(i)=\langle z_i\bar z_0\rangle,\ K(i)=\langle z_i^2\bar z_0^2\rangle$ 和 $g(r)=G(re_1)$。在 $i$ 与 $l$ 分别离 $x,y$ 至多 $\epsilon R$ 的范围内，位置比较和轴向凸性给
$$
 K(i-l)=b^2(1+O(\epsilon)),\qquad
 G(i-l)=g(2R)(1+O(\epsilon)).
$$
事实上两轴向比较距离都在 $2R\pm 4\epsilon R$ 内，由所选半径上 $k(R)\lesssim k(2R),\ g(R)\lesssim g(2R)$ 控制斜率。第一式和 $\langle q_i q_l\rangle=K(i-l)/2$ 给 (4) 第一项。第二式用两个小球分别平均并取普通磁极限，再令球缩小，给 $g(2R)/a\to d=C_0/2$。

对 $m,n\in\{0,1\}$，在全空间有
$$
 b^{-2}\langle q_*\,\vartheta q_*\, B^m(\vartheta B)^n\rangle
 =
 \frac{1}{2d}
 \left\langle
 \Big(\sum_i p_i z_i/\sqrt a\Big)
 \Big(\sum_l p_{\vartheta l}\bar z_l/\sqrt a\Big)
 B^m(\vartheta B)^n\right\rangle + O(\epsilon)+o_R(1).                \tag{5}
$$
事实上 $B$ 各项都中性，故 $q_iq_l$ 只留下两枚双荷异号的项，反号两项的平均相同。每个单项式中所有带标签点均相距固定倍数的 $R$，因为两个小球、两个球壳及其镜像彼此分离。用[双荷背景比较 (3)](projectionlimit.md)将荷二对换成 $K(i-l)/G(i-l)$ 乘一对普通腿，余项逐点为 $o(b^2 a^{m+n})$。这里用到所选半径上该文 $b_{j,2j}\asymp b$。每个普通磁窗的权绝对值之和为 $O(a^{-1/2})$，而小球权各有总和一。普通矩由复 Wick 上界至多为 $C a^{1+m+n}$，因此换掉 $K/G$ 时的 $O(\epsilon)$ 常数一致。这样得到 (5)。先把双荷也放在小球内，便不需要对被球壳包围的固定点另作反射正则性假设。

固定 $\epsilon$ 后，(5) 右边的磁矩按普通磁窗取自由场极限。令 $\epsilon\downarrow0$ 时，这个磁矩对四组 $(m,n)$ 都趋于 $d$，且差为 $O(\epsilon)$。具体来说，右半空间如有 $B$，则 $M(j)$ 对应的腿只能与右小球配对，配对值一，且只能是 $\overline{M(j)}M(h)$ 这一项。左半空间有 $\vartheta B$ 时同理，只留下共轭方向的项。剩下的两腿各是小球或外壳。把两小球换成各自中心的误差为 $O(\epsilon)$，外壳由调和函数的球平均公式精确换成中心。所以四个左端都是 $1/2+O(\epsilon)+o_R(1)$。按 $1,-1,-1,1$ 组合即得 (4) 第二项。

## 两副本相减

令
$$
 A=\frac1b[(q'_*-q_*)(B'-B)] .
$$
由 (3)、(4) 及两副本独立，
$$
 \limsup_R\lim_N\|A-T\|_{L^2(\lambda)}^2\le C\epsilon.                \tag{6}
$$
确实，同副本的 $q_* B$ 和 $q'_*B'$ 分别恢复 $q_x,q'_x$，交叉项 $q_* B'$ 和 $q'_* B$ 的反射平方范数是两个单副本反射平方范数的乘积。

另一方面，
$$
 \lim_R\limsup_N\int Z\,|A|\,d\lambda=0 .                             \tag{7}
$$
证明用[界面奇偶展开](signcut.md)的正性，这次普通腿可以位于右半盒内部。将 $B'-B$ 逐点展开，把每个实部、虚部分别用两副本的和与差写出，取方向
$$
 \Re(z+z'),\qquad\Re(z'-z),\qquad
 \Im(z+z'),\qquad\Im(z-z').
$$
它们和 $q'_i-q_i$ 在两角的符号 Walsh 基中均有非负系数。取展开系数绝对值，得到一个实测试 $D_*$，使
$$
 |A|\le b^{-1}[(q'_*-q_*)D_*]
$$
逐坐标成立。因为右半盒的边权系数非负，内部积分只是要求符号奇偶抵消，界面则固定奇偶。再与 $Z$ 作内积，还原两副本物理期望。$D_*$ 各项有两条普通腿，权的绝对值之和为 $O(a^{-1})$。展开回物理自旋，非零项要求普通腿都在双荷所在副本并与其荷相抵。两条腿距双荷至少固定倍数的 $R$，由[平坦三点估计 (2)](projectionlimit.md)逐点为 $o(ab)$。这就给出 (7)。

最后用 $\|Z\|_2=1$ 和 $T=Zt$，
$$
 \int |t|\,d\nu_N=\int Z|T|\,d\lambda
 \le \|T-A\|_2+\int Z|A|\,d\lambda .
$$
由 (6)、(7) 再令 $\epsilon\downarrow0$。每条子列都可作上述抽取，故第一矩沿所选半径趋零。第二矩由[界面范数恒等式](signcut.md)给出。于是得到 (1)、(2)。

本页得到的是平坦分支下的集中必要条件。一般子图的界面奇偶条件能产生[负协方差](signcutexample.md)，仍须在完整临界格点上排除 (2) 所需强度，或用别的估计排除 (1)。
