# 磁场概率空间上共形群的零次和一次谱隙

**条件定理，研究推导待复核。** 取三维 XY 的共形磁聚点 $P$，二点无接触，$1/2<\Delta<3/4$。用圆球面 $S^3$ 及保向共形群 $G=SO^+(4,1)$，$K=SO(4)$。这里的酉表示是**普通概率的二阶空间**上的共形搬运。所用的参数是群变换，尚未得到[报告坐标的外微分奇值](../isolation/fifth.md)。

在
$$
    \mathcal H=L^2_0(P)^{\Phi\mapsto-\Phi}
$$
上取强连续酉表示 $U$。下标零表示均值零。按[球面共形权](../isolation/dome.md#球面上的位置窗)把磁场写在圆球上，取作用约定使对场的搬运 $T_g$ 有 $T_{gh}=T_h T_g$，$U(g)F=F\circ T_g$。酉性由共形协变，强连续性由光滑磁多项式的稠密性及矩连续性。令 $X_i$ 为 $E_{0i}+E_{i0}$ 的表示微分，$M_{ij}$ 为 $E_{ij}-E_{ji}$ 的表示微分，$1\le i,j\le4$。故 $[X_i,X_j]=M_{ij}$。用同样的字母表示 Lie 代数元。

对 $K$ 不变标量 $f\in\mathcal H$ 和 $K$ 等变四元组 $v=(v_i)$，写
$$
  M_{ij}v_l=\delta_{jl}v_i-\delta_{il}v_j,\qquad
  (\partial f)_i=X_i f,\qquad
  (\partial v)_{ij}=X_i v_j-X_j v_i,\quad
  \partial^*v=-\sum_i X_i v_i .
$$
各外积槽只按递增下标计一次。取 $d=2\Delta$。则在光滑向量及其图闭包上
$$
 \boxed{\begin{aligned}
          \|\partial f\|^2&\ge d(3-d)\|f\|^2,\\
          \|\partial v\|^2&\ge(d-1)(2-d)\|v\|^2
                                  &&(\partial^*v=0).
 \end{aligned}}                                                     \tag{1}
$$
特别对任一光滑等变 $v$，存在 $K$ 不变 $f$，使
$$
       \|f\|\le[d(3-d)]^{-1/2}\|v\|,\qquad
       \|v-\partial f\|\le[(d-1)(2-d)]^{-1/2}\|\partial v\| .        \tag{2}
$$
以下不用酉表示分类。

## 光滑试验的球矩阵元

令 $A_t=U(\exp(t X_1))$，$c=\cosh t$、$s=\sinh t$，先取 $t\ge0$。对均值零的半周偶光滑磁多项式 $F,H$，
$$
                    |\langle F,A_t H\rangle|
                                         \le C_{F,H}e^{-dt}.       \tag{3}
$$
事实上[全阶截断 (1)](../../os/cluster.md#结论)对两个实色的偶磁词至少保留两条跨组边，其余按通常二点支付。此式先在平面格点用测试的绝对值积分，再传到连续场及球面。紧场的固定阶矩一致可积，球面窗可先去掉极点邻域再由可积核和 Wick 放回。球面二点为弦长的 $-d$ 次方乘常数，故两端之一在 $A_t$ 搬运后的一条跨边至多为
$$
                C\int_{S^3}(c-sx_1)^{-\Delta}\,dx
                                                  \le C e^{-\Delta t}.
$$
这里先把未搬一端按可积核积分，用另一端的共形长度因子。最后用 $c-sx_1\gtrsim e^t(1-x_1)$ 及 $\Delta<3/2$。同一组内同时搬动的两点费用不变。对 $K$ 取平均，或在四元组上作等变投影，仍保留 (3)，因为旋转不改测试的上确界。这样的两组投影在相应空间稠密，由[固定磁窗矩](../normalization.md)的次高斯性和柱函数稠密性即可。

## 中心算子和谱计算的域

在光滑向量上写
$$
             C=-\sum_i X_i^2+\sum_{i<j}M_{ij}^2 .
$$
由上述交换式以及 $[M_{ij},X_l]=\delta_{jl}X_i-\delta_{il}X_j$ 得 $C$ 与全部生成元交换。例如与 $X_l$ 的交换中，来自每一项 $-X_i^2$ 的两项与含 $i,l$ 的 $M^2$ 所给两项相消；旋转交换直接由平方和不变。对标量及等变四元组分别有
$$
   C f=\partial^*\partial f,\qquad
   (Cv)_i=-\sum_j X_j^2v_i-3v_i,\qquad
   Cv=\partial^*\partial v+\partial\partial^*v .
$$
末式逐项展开，交叉项为 $\sum_j [X_j,X_i]v_j=-3v_i$。在两空间上都是非负对称算子。

说明使用谱定理的细节。整个 $\mathcal H$ 上光滑向量中的 $C$ 本质自伴。取光滑紧支近似单位在群上卷积，可按逆对称和 $K$ 共轭不变选取，记卷积算子为 $B_\epsilon$。它自伴，送任意向量到光滑向量，并在光滑向量上与 $C$ 交换，因 $C$ 与连通群作用交换。若 $C^*u=\pm\mathrm i u$，对光滑测试移动 $B_\epsilon$ 得 $CB_\epsilon u=\pm\mathrm i B_\epsilon u$，故 $B_\epsilon u=0$，送极限即得。其闭包与全部群作用强交换，故谱投影也与全部生成元在各自定义域内交换。下文仍记闭包为 $C$。

在所用的固定 $K$ 型上，$C$ 的有界谱段由光滑向量组成。可先用 $B_\epsilon$ 磨光，有界谱段及 $K$ 型都保留。对这些向量 $\sum_i\|X_i u\|^2=\langle u,Cu\rangle+\sum_{i<j}\|M_{ij}u\|^2$，右端有常数倍的平方范数界。再作用一次 $X_i$ 后，所得向量的 $K$ 型只在原型与标准四维表示的张量积中，仍是固定有限组。由此每一固定阶导数都在该谱段一致有界，磨光列的导数逐阶为 Cauchy，取极限即可。非负性因此也传给相应谱。标量梯度的像闭包及其正交补都约化 $C$，后者在有界谱段上满足 $\partial^*v=0$。这里梯度可先取光滑域，谱投影保留光滑性。标量梯度像上 $\partial^2 f=0$ 由 $K$ 不变性直接得到。

## 一个径向方程

对 $m=3,5$，$\lambda\ge0$，记 $\varphi_{m,\lambda}$ 为
$$
        \varphi''+m\coth t\,\varphi'+\lambda\varphi=0,
               \qquad \varphi(0)=1,\quad\varphi'(0)=0 .
$$
令 $a(m-a)=\lambda$，在实根时取小根，在共轭根时取虚部非负的一根。则
$$
       \varphi_{m,\lambda}(t)
                =\int_{S^m}(c-s x_1)^{-a}\,d\sigma_m(x)             \tag{4}
$$
用均匀概率。代入方程，用 $u=x_1$ 的权 $(1-u^2)^{(m-2)/2}$ 分部积分即得。初值由对称性，唯一性由先把方程乘 $s^m$ 后两次积分，在短区间收缩即可。实根情形 $\varphi\ge e^{-at}>0$ 且 $|\varphi'|\le a\varphi$。若 $\operatorname{Re}a\ge a_0$，$0<a_0\le m/2$，则
$$
       |\varphi|+\frac{|\varphi'|}{1+\sqrt\lambda}
                      \le C_m (1+t)e^{-a_0 t}.                     \tag{5}
$$
这是在 (4) 中用 $|s-cu|\le c-su$，再将积分在 $1-u=e^{-2t}$ 分开，外段最坏只付一个对数。

## 标量

对 $K$ 不变 $f,g$，有
$$
                   \langle f,A_t g\rangle
                       =\langle f,\varphi_{3,C}(t)g\rangle .        \tag{6}
$$
确实对 $j>1$，
$$
              A_t X_j=(c A_t M_{1j}-M_{1j} A_t)/s .                \tag{7}
$$
在 $\langle f,A_t Cg\rangle$ 中用 (7) 处理 $X_j^2$ 的第一枚 $X_j$，$M_{1j} X_j g=X_1g$，得到 (6) 的方程。先在有界谱段上把第二个变量视为可变，因 $C$ 有界，(4) 的同一积分唯一性对取值于对偶空间的方程有效；再取谱极限。取 (3) 中稠密的标量投影，若有质量在 $[0,d(3-d))$，则某个 $a\le d-\epsilon$ 的子段有正质量，给至少常数倍 $e^{-(d-\epsilon)t}$。其余实根非负，非实根按 (5) 至多 $C(1+t)e^{-3t/2}$。与 (3) 矛盾，得 (1) 首行。于是梯度像闭，按闭包理解。

## 余闭向量

对 $\partial^*v=0$ 的等变四元组及另一等变四元组 $w$，置
$$
            p(t)=\langle w_1,A_t v_1\rangle,\qquad
            q(t)=\langle w_j,A_t v_j\rangle\quad(j>1).
$$
$q$ 与 $j$ 无关，因固定第一轴的旋转。先限于有界谱段。用 $\sum X_i v_i=0$ 及 (7) 得
$$
                  p'+3(c p-q)/s=0.                                \tag{8}
$$
写 $a_{ij}=X_i v_j-X_j v_i$。则
$$
 \begin{aligned}
    \langle w_j,A_t a_{1j}\rangle &= q'+(c q-p)/s,\\
    \langle w_1,A_t (Cv)_1\rangle
          &=-\sum_{j>1}\langle w_1,A_t X_j a_{j1}\rangle
             =-\frac3s\left(q'+\frac{c q-p}{s}\right).
 \end{aligned}
$$
末式用 $M_{1j}a_{j1}=0$ 和 $M_{1j} w_1=-w_j$。代入 $q=cp+sp'/3$，得到
$$
           p''+5\coth t\,p'+6p+\langle w_1,A_t(Cv)_1\rangle=0 .
$$
$p(0)=\langle w,v\rangle/4$，$p'(0)=0$，后者由 $K$ 中把第一轴反号的旋转得到。故
$$
 \begin{aligned}
      p(t)&=\tfrac14\langle w,\varphi_{5,6+C}(t)v\rangle,\\
      q(t)&=\tfrac14\langle w,
              (c\varphi_{5,6+C}+\tfrac s3\varphi'_{5,6+C})(t)v\rangle .
 \end{aligned}                                                     \tag{9}
$$
同 (6) 一样先用有界谱段。特别 $w$ 为梯度时两矩阵元为零，交换两端并把 $t$ 改为 $-t$ 同样成立。

对 $v=w=\partial f$，横向矩阵元为
$$
       \langle X_j f,A_t X_j f\rangle
             =-\frac1s\frac{d}{dt}\langle f,A_t f\rangle ,
$$
由 (7) 及 $M_{1j}X_j f=X_1 f$。故在 $t\ge1$ 时其模至多 $C(1+t)e^{-(1+d)t}\|\partial f\|^2$，由 (1) 首行、(5)–(6)。本式对梯度像取闭包仍成立。

现在将 (3) 中稠密的等变四元组正交投到余闭空间，记为 $v$。投影与 $C$ 交换，故 $v$ 有有限的 $C$ 一阶谱矩。由梯度项的估计及交叉项为零，(9) 中 $w=v$ 的 $q$ 仍为 $O_v(e^{-dt})$。对谱值 $\lambda\le1/4$，(9) 中小根为 $a=2+\sigma$，$\lambda=\sigma(1-\sigma)$，$0\le\sigma\le1/2$。由 (4)，
$$
            c\varphi+\tfrac s3\varphi'
                       \ge (c-a s/3)\varphi
                       \ge \tfrac1{12}e^{-(1+\sigma)t}.
$$
对 $\lambda>1/4$，(5) 给 $C(1+\sqrt\lambda)(1+t)e^{-3t/2}$ 上盖，一阶谱矩足够在 (9) 取极限并积分。若 $\sigma<d-1$ 的谱有正质量，就在某一段 $\sigma\le d-1-\epsilon$ 有正质量，再与 $q$ 的衰减矛盾。这证明 (1) 第二行。最后对 $v$ 分解出梯度和余闭项，梯度的旋度为零，即得 (2)。
