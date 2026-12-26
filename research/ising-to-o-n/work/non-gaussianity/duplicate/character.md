# 用带场特征函数控制有号磁窗直到方差尺度

**研究推导，待复核。** 沿用[反正切差商](../onset/arctan.md)的有限铁磁球面图、任意实背景场和一根共同空轴。$Z,U$ 为这一轴的任意两枚非负磁窗。设
$$
      \mathbb E Z^2+\mathbb E U^2\le C,\qquad
            -\operatorname{cum}_4 Z\le C\eta^4,\qquad
                         0<\eta<1/2.
$$
只要求第一窗近高斯。对任意 $0<q<1/2$、任意实数 $x,y$，置 $T=\max(1,|x|,|y|)$，则
$$
 \boxed{\quad
   \log\mathbb E e^{xZ+yU}\le
            \tfrac12\mathbb E(xZ+yU)^2+
                C_q |xy|\min\{1,(\eta^2 T)^q\}.
       \quad}                                                       \tag{1}
$$
常数仅依赖 $C,q$。特别 $T=o(\eta^{-2})$ 就足以使交叉项的误差系数趋零，允许任意相对大小和符号。这个范围内沿第一窗的方差在主阶不受场强影响，由根乘积上每项 $1-(1-u^2)/(1+u^2)^2\lesssim u^2$ 可知。关键增益来自第二窗在第一窗带场下的**整个特征函数**，对其模取对数作实轴平均。

## 从行列式的模到谱计数

取[实稳定两变量逼近](../largefield/gauss.md#两个正方向之间的矩阵)，把 $\mathbb E e^{-\mathrm i(a Z+b U)}$ 在复紧集上一致逼近为
$$
          \det(H+a A_0+b B_0)/\det H,\qquad
        H=H^{\mathsf T}\text{ 可逆},\quad A_0,B_0\succeq0.
$$
保留[两根磁窗的记号](compact.md#过渡矩阵)，
$$
 \begin{gathered}
   D=A_0^{1/2}H^{-1}A_0^{1/2},\quad E=B_0^{1/2}H^{-1}B_0^{1/2},
      \qquad J=B_0^{1/2}H^{-1}A_0^{1/2},\\
    \|D\|_{\rm F}+\|E\|_{\rm F}+\|J\|_{\rm F}\lesssim1,\qquad
    \operatorname{tr}D^4\lesssim\eta^4 .
 \end{gathered}                                                     \tag{2}
$$
下文的逼近总是先固定图和 $\eta$。这些界对充分靠后的逼近成立。对 $t\ge0$ 置
$$
 \begin{aligned}
       M(t)&=J(I+t^2D^2)^{-1}J^{\mathsf T},&
       N(t)&=JtD(I+t^2D^2)^{-1}J^{\mathsf T},\\
       A&=E-tN(t),&B&=t M(t)\succeq0.
 \end{aligned}
$$
取 $a=\mathrm i t$，除以 $b=0$ 的值，按 Schur 补给出
$$
  \det(I+b(A-\mathrm i B))\ \longrightarrow\
              \frac{\mathbb E e^{tZ-\mathrm i b U}}{\mathbb E e^{tZ}}.
$$
右侧在实 $b$ 上模不超过一。故在 $0\le t\le\eta^{-2}$，$|b|\le C_0\eta^{-2}$ 上，左端的对数模至多 $\epsilon$，其中 $\epsilon$ 随逼近趋零，$C_0$ 为任意预先选取的常数。

对实对称矩阵 $V$ 令 $n_V(z)$ 为绝对值大于 $z$ 的特征值个数。若 $z\ge 2\eta^2/C_0$，则
$$
  \boxed{\qquad
       n_B(z)\lesssim
           \sum_j \min\{1,a_j^2/z^2\}+\epsilon ,
        \qquad a_j=\operatorname{eig}_j(A).
     \qquad}                                                        \tag{3}
$$
对 $1/z\le |b|\le 2/z$，除掉有限个 $b$，有精确分解
$$
 \begin{aligned}
    \log|\det(I+b(A-\mathrm i B))|
      &=\log|\det(I+bA)|+
              \tfrac12\log\det(I+b^2 L_b^2),\\
                  L_b&= B^{1/2}(I+b A)^{-1}B^{1/2}.
 \end{aligned}
$$
把 $(I+bA)^{-1}$ 在 $|A|>z/4$ 上的特征值换成一，所得逆矩阵下界为 $I/2$。代入 $L_b$ 只改变秩至多 $n_A(z/4)$ 的一项。所以 $L_b$ 至少有 $n_B(z)-n_A(z/4)$ 个特征值大于 $z/2$，第二项至少为常数乘这个差。

按上述两个实区间上的归一 Lebesgue 测度平均。对 $|a_j|\le z/4$，第一项的相应平均是 $\log|1-b^2 a_j^2|/2$ 的平均，至少为 $-C a_j^2/z^2$。其余每个特征值只损失常数，将 $b z$ 作变量，提取 $|a_j|/z\ge1/4$ 后用 $\log|u|$ 的负部可积即可。与统一上界 $\epsilon$ 合并，得到 (3)。这个步骤避开了把非正规矩阵的虚部特征值同自身特征值虚部作比较。

## 过渡矩阵在任意子空间的质量

对正半定矩阵用 $\operatorname{tr}_r$ 表前 $r$ 大特征值之和，不足时补零。先对 $1\le r\le C_1\eta^{-4}$、$0<t\le\eta^{-2}$ 证明
$$
        \operatorname{tr}_r M(t)
          \ \lesssim\ \frac{\sqrt r}{t}+\|N(t)\|_{S_1}.             \tag{4}
$$
常数 $C_1\ge1$ 预取足够大，使它也控制 (2) 的四次迹常数。取 $C_0\ge2\sqrt{C_1}$。由奇异值计数的三角不等式，
$$
    \sum_j\min\{1,a_j^2/z^2\}
           \le\int_0^z\frac{2u}{z^2}
                 \big(n_E(u/2)+n_{t N(t)}(u/2)\big)\,du .
$$
对 $z\ge z_0=r^{-1/2}$ 积分，右边第一项至多 $4\|E\|_{\rm F}^2/z_0$，第二项至多 $4t\|N(t)\|_{S_1}$，逐个奇异值积分即可。又 $\|B\|_{\rm op}\lesssim\eta^{-2}$，所以 (3) 的 $\epsilon$ 只须积分到这一上界，费用对靠后的逼近可取至多一。用
$\operatorname{tr}_r B\le r z_0+\int_{z_0}^\infty n_B(z)\,dz$
并除以 $t$ 即得 (4)。

以下给第一窗谱的一个分布估计。用 $D$ 的实特征基，记特征值为 $d_j$，置
$$
        R=J^{\mathsf T}J,\qquad
             F(s)=\sum_{|d_j|>1/s} R_{jj}.
$$
则对每个 $0<\theta<1$ 有
$$
 \boxed{\qquad
        F(s)+\|N(s)\|_{S_1}\lesssim_\theta
              \min\{1,(\eta^2 s)^\theta\},\qquad s>0 .
       \qquad}                                                      \tag{5}
$$
的确对 $0<t<s\le\eta^{-2}$，子空间
$\operatorname{span}\{J e_j:|d_j|>1/s\}$
的维数 $r\le C_1\eta^4 s^4$。把 $M(t)$ 压缩到这一子空间取迹，每个 $1/s<|d_j|\le1/t$ 的指标都贡献至少 $R_{jj}/2$。由 (4)，
$$
 \begin{aligned}
        F(s)&\le F(t)+C\big(\eta^2s^2/t+\|N(t)\|_{S_1}\big),\\
        \|N(t)\|_{S_1}
               &\le\sum_j R_{jj}\min\{1,t|d_j|\}
                     =\int_0^1 F(t/u)\,du .
 \end{aligned}                                                      \tag{6}
$$
$r=0$ 时第一式自动成立。记 $L=\sup_{s>0} F(s)/(\eta^2s)^\theta$，对每个逼近显然有限。取 $t=s/A$，除以 $(\eta^2s)^\theta$，右边至多
$$
               (1+C/(1-\theta))A^{-\theta} L+C A .
$$
取仅依赖 $\theta$ 及 (2) 常数的充分大 $A$，使第一项至多 $L/2$。在 $s>\eta^{-2}$ 用 $F(s)\le\|J\|_{\rm F}^2\lesssim1$，合得 $L\lesssim_\theta 1$。再用 (6) 得 (5)。

令 $q=\theta/(1+\theta)$。对每个整数 $r\ge1$，
$$
     \boxed{\qquad
           \operatorname{tr}_r R\lesssim_q
                   \min\{1,(\eta^2\sqrt r)^q\}.
         \qquad}                                                    \tag{7}
$$
只须看 $r\le\eta^{-4}$。有
$$
    0\le\operatorname{tr}(J J^{\mathsf T}-M(t))
       \le\int_0^1 F(t/u)\,du
       \lesssim_\theta (\eta^2t)^\theta ,
$$
且差矩阵正半定。因此以 (4) 加右端上控 $\operatorname{tr}_r R$，取
$t=\eta^{-2}(\eta^2\sqrt r)^{1/(1+\theta)}$ 即得 (7)。本式与 (5) 都一致于所取的秩、子空间和剂量。

## 有号场的上界

当 $T\le\eta^{-2}$，取 $r=\lceil T^2\rceil$，把 $J$ 分为前 $r$ 项奇异值展开 $J_1$ 及其余项 $J_0$，置 $\omega=(\eta^2T)^q$。(7) 给出
$$
           \|J_1\|_{\rm F}^2\lesssim_q\omega,\qquad
           \|J_0\|_{S_4}^2\lesssim_q\omega/T.
$$
后式只须用 $s_j(J)^2\lesssim_q \eta^{2q} j^{-1+q/2}$ 平方后从 $r$ 起求和。用收缩矩阵
$R_D=(I+\mathrm i xD)^{-1}$、$R_E=(I+\mathrm i yE)^{-1}$，写
$$
         L=R_D J^{\mathsf T}R_E J,\qquad
         L_0=R_D J_0^{\mathsf T}R_E J_0 .
$$
有
$$
 \begin{aligned}
     \|L-L_0\|_{S_1}&\lesssim_q \omega ,&
        \|L_0\|_{\rm F}&\lesssim_q\omega/T ,\\
     \left|\operatorname{tr} L_0-\operatorname{tr}R\right|
                                 &\lesssim_q\omega .
 \end{aligned}
$$
首项展开成两项，每项有一枚 $J_1$。用迹范数的对偶和奇异值迹不等式，每项至多为 $\sum_{j\le r}s_j(J)^2$，这里无需对 $\omega$ 开根。第二项用 Schatten Hölder。末式逐个撤去预解式，各与单位阵之差的二范数至多 $C T$，另付 $\|J_1\|_{\rm F}^2$ 即可。

在 $(\mathrm i x,\mathrm i y)$ 处的逼近行列式除去两份单窗因子即为 $\det(I+xy L)$。用[二范数和迹范数分项](compact.md#有限秩只付一次)得
$$
 \begin{aligned}
    \log|\det(I+xy L)|
        &\le xy\Re\operatorname{tr} L_0
             +C |xy|\|L-L_0\|_{S_1}+C x^2 y^2\|L_0\|_{\rm F}^2\\
        &\le xy\operatorname{tr} R+C_q |xy|\omega .
 \end{aligned}
$$
在逼近极限 $\operatorname{tr}R\to\mathbb E ZU$。单窗各自用实根乘积的次高斯上界，得到 (1)。最后 $T>\eta^{-2}$ 时对两份单窗以 $|x|/(|x|+|y|)$ 及互补权用 Hölder，同样给出 $O(|xy|)$ 的上界，任一系数为零直接用单窗即可。

另有不需切分秩的后果。由 (5)，
$$
         0\le\mathbb E ZU-\frac{\mathbb E_{tZ}U}{t}
                   \lesssim_\theta\min\{1,(\eta^2 t)^\theta\} ,
                     \qquad t>0,\quad 0<\theta<1 .
$$
事实上后一均值商为 $\operatorname{tr}M(t)$ 的逼近极限。这个单弱腿误差以两窗二阶矩有界为前提，并未按两者之间可能很小的协方差再归一。
