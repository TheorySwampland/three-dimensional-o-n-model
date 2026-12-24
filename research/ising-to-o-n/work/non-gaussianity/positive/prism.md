# 向前的正平均和单镜面外侧读数

**研究推导，待复核。** 对[公共报告的对角积分](multiple.md)，给出单镜面上撤掉近处报告后改变平均尺度的一步。输入写成有限份正交镜像上的带窗读数。本页不估计这些输入随报告范围的增长。

## 格点上的单侧外推

给定 $\epsilon\in(0,1)$，取整数 $K\ge 4+4/\epsilon$。对整数 $n\ge1$，令 $T=Kn^2$。存在实数 $c_t$ 使得
$$
    \sum_{t=1}^T |c_t|\le 1+\epsilon,\qquad
    p(0)=\sum_{t=1}^T c_t p(t)\qquad(\deg p\le n).             \tag{1}
$$
事实上 Markov 多项式导数界在 $[0,T]$ 上给出
$\|p'\|_\infty\le (2n^2/T)\|p\|_\infty$。从最大值位置移到 $\{1,\ldots,T\}$ 中相距至多一的格点，再把取零值泛函等范延拓即可。

令 $\ell\ge 8T$。固定三个坐标的朝向，独立取有此符号、绝对值在 $[\ell/(4T),\ell/(2T)]$ 的均匀整数，组成 $j$。$\tau_v$ 把一份读数的全部支撑按 $v$ 平移。令
$$
     A_t U=\mathbb E_j\,\tau_{tj}U,\qquad
     A U=\sum_{t=1}^T c_t A_t U,\qquad W=U-A U.               \tag{2}
$$
各 $A_t$ 是正平均，每个方向前进至少 $\ell/(4T)$ 而至多 $\ell/2$。若 $U$ 是 $q$ 的质量一正窗，$A_t U$ 仍是质量一正窗，每个系数至多 $C T^3/\ell^3$，因为 $j\mapsto tj$ 单射。以下也允许 $U$ 是单点。用 $a_0=1,a_t=-c_t$ 表示差分权。对固定的 $j$，沿直线 $\{tj\}$ 的每个次数至多 $n$ 的多项式均被这些权消掉。

## 空带内留下一枚真实插入

取[偶周期端点](../../continuity/endpoint.md)的三维最近邻球面模型，$N=3,4$，在全格极限态 $\mu$ 计算。用[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)、[整面正性](../../continuity/glue.md)及[联合谱锥](../../ward/flux/cone.md#联合谱的下界)。谱锥只用坐标及面对角反射，端点态的适用性亦见[平面读数](../../ward/density.md)。振幅 $q$ 与似然用[正交镜像](multiple.md#设定)的记号。

以 $x$ 轴作转移方向。设 $U$ 为支在离 $i$ 至多 $\ell$ 的格盒内的有界实函数，$F,H$ 分别支在 $x\le i_x-d$ 和 $x\ge i_x+d$，其中 $d\ge C_0\ell$，$C_0$ 充分大。取
$$
  d_1=\lfloor d/2\rfloor,\quad d_2=\lfloor d/10\rfloor,\quad
  f=\mathbb E_\mu[F\mid\Pi_{i_x-d_1}],\quad
  g=\mathbb E_\mu[H\mid\Pi_{i_x+d_1}].
$$
这里 $\Pi_b$ 表 $x=b$ 整面。记
$$
 \begin{aligned}
   D_t^- &=\|\mathbb E_\mu[F\,\tau_{tj}U\mid\Pi_{i_x+t j_x+d_2}]\|_2,\\
   D_t^+ &=\|\mathbb E_\mu[H\,\tau_{tj}U\mid\Pi_{i_x+t j_x-d_2}]\|_2 .
 \end{aligned}
$$
对每个上述 $j$ 有
$$
 \left|\sum_{t=0}^T a_t\mu[F\,\tau_{tj}U\,H]\right|
   \le C e^{-c n}\left(
       \|f\|_2\sum_{t=0}^T |a_t|D_t^+
          +\|g\|_2\sum_{t=0}^T D_t^-\right).                    \tag{3}
$$
特别右侧使用真实格点的 $U$，不取它作为乘法算子的上确界。若要先对报告积分，还可只对右侧保留确定的正加权和。

为证 (3)，以 $Q$ 表含 $U$ 的板核，左右两面为 $x=i_x\pm d_2$。其双线性型为两面函数相乘再乘 $U$ 的期望。把各面平移到共同的 $L^2$ 空间，由 Markov 性，
$$
       \mu[F\,\tau_{tj}U\,H]
          =\langle A(t) f,Q B(t)g\rangle,\qquad
       D_t^-=\|Q^* A(t)f\|,\quad D_t^+=\|Q B(t)g\|.
$$
$A(t),B(t)$ 为步数 $d_1-d_2\pm t j_x$ 的正转移，并同时作切向平移以把板核移回原位。它们在 $|t|\le 32 T$ 有范数至多一的解析延拓。确实联合谱上乘子为
$\exp[-(d_1-d_2\pm t j_x)E-\mathrm i t j_\perp\cdot p]$，切向符号也可随平移约定反向。$|p|\le C E$ 及 $T|j|\lesssim\ell$ 给出所需界。内积只在实格点使用。

取 $k=\lfloor n/2\rfloor$，在 $\{0,\ldots,T\}$ 选 $k+1$ 个互异节点 $t_b$，使 Vandermonde 行列式绝对值最大。Lagrange 基 $L_b$ 在全格上绝对值至多一。将 $A(t)$ 的 $k$ 次 Taylor 近似插值，得到
$$
       \max_{t=0,\ldots,T}
       \left\|A(t)-\sum_b L_b(t)A(t_b)\right\|
                             \le C(k+2)32^{-k}.
$$
将误差项直接与 $Q B(t)g$ 配对。其余各项先把 $Q^*$ 放到真实节点 $A(t_b)f$ 上，再利用
$$
          \left\|\sum_t a_t L_b(t) B(t)\right\|
                                   \le C 32^{-(n-k)} .
$$
因为 $B(t)$ 到 $n-k$ 次的 Taylor 多项式乘 $L_b$ 被 (1) 完全消掉，余项在实格点按范数一致可控。合并即得 (3)。

## 单面外侧的三块报告

以 $X_a,Y_b,Z_c$ 表坐标等于下标的整格镜面。取 $h\ge C_1\ell$，$C_1$ 为充分大的常数。设
$$
  i_x\ge20h,\qquad i_y\ge b+10h,\qquad i_z\ge c+10h .
$$
报告 $D=D_y\cup D_z\cup D_x$ 互不相交，都在 $x\ge20h$，并且
$$
 \begin{array}{ll}
  D_y\subset\{y\le b-h\}, & D_z\cup D_x\subset\{y\ge b+h\},\\
  D_z\subset\{z\le c-h\}, & D_x\subset\{z\ge c+h,\ x\ge i_x+10h\}.
 \end{array}                                                     \tag{4}
$$
允许空块。各块的精度是确定的，各自用独立纯噪声，复制到镜像时同一位置始终用同一参数。用 $G_{E,\Gamma}(V)$ 表[同参镜像半范数](multiple.md#设定)，其中 $E$ 是所用的报告子集，$\Gamma$ 列出使用的镜面。下式以 $U$ 已经除以所需单位为准，若改回原单位，结论也整体乘回。

记 $\mathcal B\ge1$ 为下列各项的共同上界。

* $\mathbb E_0G_{E,\Gamma}(1)$，取 $(D_y;X_0,Y_b)$ 和 $(D_z;X_0,Y_b,Z_c)$。
* $\mathbb E_0G_{E,\Gamma}(1+|V|^2)$，取
$$
 \begin{gathered}
    (D_z\cup D_x;X_0,Y_{b'}),\qquad
    (D_x;X_a,Y_b,Z_{c'}),\\
    |b'-b|,|c'-c|\le h/2,\qquad
    a=0\ \text{或}\ \big||a|-i_x\big|\le 2h .
 \end{gathered}                                                   \tag{5}
$$
$V$ 取 $U$ 经坐标反射和平移所得的单份窗，要求与该子集在同一开区域，离各镜面至少 $c_* h$。$c_*>0$ 取充分小的固定常数。对空块选用对应的开区域。由半范数三角不等式和保序性，同一区域中两份窗的乘积也有这一上界。这里用 $2|V_1 V_2|\le V_1^2+V_2^2$。对带符号函数 $J$，总有 $G_{E,\Gamma}(J)\le G_{E,\Gamma}(|J|)$，这是先在期望中取绝对值的结果。

则有
$$
     \boxed{\quad
        \mathbb E_0 G_{D,X_0}(W)
                       \le C_K e^{-c_2 n}\mathcal B^3 .
             \quad}                                               \tag{6}
$$
只需要有限多个外推点。特别 (5) 的第二种只会用 $O_K((1+n)^C)$ 组不同构形来处理每个固定 $j$，且各组都保留 $h$ 正比例的间隙。

### 错开两次横向反射

由三角不等式先固定 $j$，令 $W_j=\sum_{t=0}^T a_t\tau_{tj} U$。记 $\theta_x,\theta_y,\theta_z$ 为对 $X_0,Y_b,Z_c$ 的反射，$L_E$ 为报告 $E$ 的单份似然。下文用 $\tau_s$ 简写沿 $x$ 平移 $s$ 格。记
$$
    R_E=(W_j L_E)\,\theta_x(W_j L_E),\qquad
    B_E(s)=\mu[R_E\,\tau_s\theta_y R_E].
$$
对 $G_{D,X_0}(W_j)^2$ 沿 $Y_b$ 作反射 Cauchy，令 $E=D_z\cup D_x$，得到
$$
     G_{D,X_0}(W_j)
       \le G_{D_y,(X_0,Y_b)}(1)\,B_E(0)^{1/4}.
$$
两项报告可分别积分。因为 $R_E$ 在 $Y_b$ 高侧且离面至少 $h$，$B_E(s)$ 在 $|s|\le c_3h$ 有解析插值，盘上界为
$$
   \|\mathbb E_\mu[R_E\mid Y_{b'}]\|_2^2
        =G_{E,(X_0,Y_{b'})}(W_j)^4,\qquad b'=b+\lfloor h/2\rfloor .
$$
这是以 $y$ 作时间，在余下的正转移上使用联合谱锥，两个端向量各用同一反射范数。该上界开四次根的积分至多 $3\mathcal B$。

在 $[\delta_1 h,2\delta_1 h]$ 内取 $n_1+1$ 个近等距整数，$\delta_1>0$ 充分小且固定。只要 $1\le n_1\le \delta_1 h/4$，由[实节点外推](../../ward/flux/chart.md#消除所有退化投影)，
$$
      |B_E(0)|\le
        C 2^{-n_1} G_{E,(X_0,Y_{b'})}(W_j)^4
                         +C^{n_1}\sum_s |B_E(s)|.                \tag{7}
$$
求和只过所选节点。接下来固定其中一个 $s$。

令 $S_s=R_{D_x}\,\tau_s\theta_y R_{D_x}$，
$B_s(v)=\mu[S_s\,\tau_v\theta_z S_s]$。沿 $Z_c$ 再作反射 Cauchy，得
$$
       |B_E(s)|^{1/4}
          \le G_{D_z,(X_0,Y_b,Z_c)}(1)\,B_s(0)^{1/8}.
$$
确实低侧反射后是 $\mu[J\,\tau_s\theta_y J]$，其中 $J$ 为 $D_z$ 的似然沿 $X_0,Z_c$ 取四份。切移 $\tau_s$ 与 $\theta_z$ 交换，在 $Y_b$ 反射空间中为酉算子，因此此项至多 $\mu[J\,\theta_y J]$。

同样 $B_s(v)$ 在 $|v|\le c_3h$ 可作解析插值，上界为
$\|\mathbb E_\mu[S_s\mid Z_{c'}]\|_2^2$，其中 $c'=c+\lfloor h/2\rfloor$。用同一切移酉性，该上界至多 $G_{D_x,(X_0,Y_b,Z_{c'})}(W_j)^8$。取 $0<\delta_2<\delta_1/10$ 固定，在 $[\delta_2 h,2\delta_2 h]$ 内同样选 $n_2+1$ 个节点，得到
$$
       |B_s(0)|\le
        C 2^{-n_2} G_{D_x,(X_0,Y_b,Z_{c'})}(W_j)^8
                           + C^{n_2}\sum_v |B_s(v)|.             \tag{8}
$$
到这里不曾对同一份报告里的不同镜像独立采样。

### 分开的八份插入

在 (8) 的每个实节点上，$B_s(v)$ 中八份 $W_j$ 的中心 $x$ 坐标为
$$
       \pm i_x+\omega,\qquad \omega\in\{0,s,v,s+v\}.
$$
取 $d=\lfloor\delta_2 h/4\rfloor$，先使 $C_1$ 足够大，以保证 $d\ge C_0\ell$。选 $+i_x$ 处未作切移的那一份使用 (3)。另外七份及所有 $D_x$ 似然完全在空带之外。左边的 $F$ 有四份报告，原来都经过 $X_0$ 反射，右边的 $H$ 有四份报告，原来都没经过 $X_0$ 反射。两边在 $Y_b,Z_c$ 的每个象限都有一份。

对 (3) 的 $\|f\|_2,\|g\|_2,D_t^\pm$ 中任一项 $J$，有
$$
                 \mathbb E_0 J^{1/4}\le C\mathcal B .              \tag{9}
$$
说明镜面和指数。$J^2$ 是在某个 $x=a_0$ 的反射矩，$|a_0-i_x|\le d$。反射与 $Y_b,Z_c$ 的反射交换。对后两轴依次用 Cauchy，将四个象限分别复制，得 $J^2$ 至多是四个八份反射矩的几何平均。每一项只用对应象限原有的单份报告及至多两份窗。确实 $F,H$ 在该象限至多已有一份 $W_j$，$D_t^\pm$ 再加一份 $\tau_{tj} U$。这些窗与反射面仍有 $h$ 正比例的间隔，其中最小间隔可取 $d_2-2\ell$ 与 $h/2$ 的较小者。

在各个八份矩中，先用 $Y_b,Z_c$ 的反射把单份报告选回原象限。再把 $x$ 轴平移 $-\omega$，对左侧报告还要令 $x\mapsto -x$。于是报告成为原来的 $D_x$，镜面为 $X_{a_0-\omega}$ 或 $X_{\omega-a_0}$。特别左侧的额外窗可能被移至 $-i_x$ 附近，(5) 特意保留这类镜面。将 $W_j$ 按 $\sum |a_t|\le3$ 展开，各八份矩的八次根积分由 (5) 控制。对上述四项的几何平均使用 Hölder 即得 (9)。

对 (3) 开八次根，再以 Cauchy 和 (9) 积分。对 $t$ 的有限和即使逐项开根也只损失 $O(1+T)$，从而
$$
           \mathbb E_0 |B_s(v)|^{1/8}
                            \le C K e^{-c_4 n}\mathcal B .
$$
现在先取 $n_2=\max(1,\lfloor\lambda_2 n\rfloor)$，$\lambda_2$ 充分小，使 (8) 开八次根后的插值代价被 $e^{-c_4 n/2}$ 吸收，得到 $B_s(0)^{1/8}$ 的积分仍有指数衰减。再取 $n_1=\max(1,\lfloor\lambda_1 n\rfloor)$，$\lambda_1$ 更小，以同样方式吸收 (7) 的插值代价。节点数的任意固定次幂都可通过减小指数常数吸收。每次只在独立的报告子集之间作积分分解，故总共至多三个 $\mathcal B$ 因子。最后对 $j$ 平均，证明 (6)。其中 $C_K$ 可取 $C K$，$c_2$ 与 $K$ 无关。

## 交叉协方差改窗

[正交镜像的交叉和](multiple.md#设定)满足 $Q(U)\ge0$，这里允许 $U$ 带符号。确实
$\mathcal N((1+tU)L)$ 在零点的二阶导数是 $2G T(U)/m$，半范数凸性给出结论。因此 $\sqrt Q$ 是半范数，且
$$
   \sqrt{Q(U)}
       \le (1+\epsilon)\max_{1\le t\le T}\sqrt{Q(A_t U)}
                                       +\sqrt{Q(W)} .              \tag{10}
$$
若已有 $\mathbb E_0G(W)\le L$ 且 $\mathbb E_0G(1+|W|^4)\le H$，则
$$
                  Q(W)\le C_m L^{2/3} H^{1/3}.                    \tag{11}
$$
逐份镜像的混合积不等式先给
$G T(W)\le C_m G(W)^2/G$，因为公共均值的平方项非正。再由 Hölder，
$G(W)\le G(|W|)\le G^{3/4}G(|W|^4)^{1/4}$。用此界控制 $G(W)^{4/3}$，另留 $G(W)^{2/3}$ 积分即得。单面时 (6) 提供 $L$，$H$ 还需原报告上的带窗上界。由 (2) 和三角不等式可把 $H$ 换成 $C$ 倍各单份平移窗的四次矩半范数积分的上确界。

这样每次应用[近项估计](multiple.md#结论)时只需处理正窗 $U$，撤完这一轮的近处报告后再用 (10)。下一轮保留一份正窗 $A_t U$，支撑仅增加 $\ell/2$。若各轮尺度至少倍增，下一轮仍满足这里对支撑的假设。也可逐轮选择 $\epsilon$ 使其总和有界，此时 (10) 沿层的乘积代价有界。
