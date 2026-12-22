# 保留颜色的有序积分

**研究稿，待复核。** 使用[同窗多桥](batch.md)、[经验矩和可积性](moment.md)、[大纵场的边缘](field.md)。仍取共同纵向颜色 $X$，其余颜色合称横向。以 $\mathbf X$ 表全体已含 $\sqrt2$ 的实色，$e$ 为第一色向量。令 $T(x)$ 为实对称无迹矩阵的光滑紧支窗，取在[磁链公式 (2)](../tensor/apply.md#结论)的一个允许词族内。置
$$
       D(T)=\frac12\sum_i \mathbf X_i^{\mathsf T}T(i/R)\mathbf X_i/m_R .
$$
沿一条实际桥，端点为 $a,b$，位置为 $I_\ell$，总时间为 $\zeta$。写
$$
   J_\gamma(T)=\mathbf1+
       \sum_{n\ge1}\frac1{m_R^n}
       \int_{0<\ell_1<\cdots<\ell_n<\zeta}
          T(I_{\ell_1}/R)\cdots T(I_{\ell_n}/R)
                                           \,d\ell_1\cdots d\ell_n .
$$
表中的积按起点往终点排列。连续对应物为
$$
                   \mathcal G(T)=G+\sum_{n\ge1}\alpha^n G(TG)^n ,
$$
其中标量 $G$ 作用于颜色的各分量。以下对 $T$ 只用逐次系数，两式均可按固定窗的若干形式参数极化。

## 三个端点型

令 $g$ 为横向向量值光滑实磁窗，$|g|\le C f$。在 $\Pi_{k,t}$ 的第 $i$ 条桥上用 $J_i=J_{\gamma_i}(T)$，记
$$
        U_i=e^{\mathsf T}J_i e,\qquad
        A_i=\frac{g(a_i/R)^{\mathsf T}J_i g(b_i/R)}
                            {f(a_i/R)f(b_i/R)},\qquad
        B_i=\frac{g(a_i/R)^{\mathsf T}J_i e}{f(a_i/R)} .
$$
同名的无下标量 $U,A,B$ 分别为 $ef,ef$、$g,g$、$g,ef$ 两端夹 $\mathcal G(T)$ 的读数。真实桥反向时 $J$ 转置，所以端点同时调换不影响积分。

置 $s=t^2/2$，另用普通源参数 $a$，
$$
  \mathcal Z(s,a,T)
       =\langle e^{t X_f+a\mathbf X(g)+D(T)}\rangle_q,\qquad
  M_p(T;t)=\langle e^{D(T)}\rangle_{p,t}.
$$
$M_p$ 在最后余图取含 $tX_f$ 的归一真空。记
$\mathcal Z_0=\mathcal Z|_{a=0}$，写
$$
       \partial_a\mathcal Z|_{a=0}=t\mathcal Z_B,\qquad
       \partial_a^2\mathcal Z|_{a=0}=\mathcal Z_A+2s\mathcal Z_{BB}.
$$
其中 $\mathcal Z_A$ 只计两枚 $g$ 端直接连路，$\mathcal Z_{BB}$ 则是它们分别通向纵源的项，已经除掉 $t^2$。对 $H=1,B,A,BB$，分别取 $l=0,1,1,2$ 条指定路，令 $H_*=1,B_1,A_1,B_1 B_2$。则对任意整数 $j\ge0$ 有
$$
      \boxed{\quad
        \frac{\partial_s^j\mathcal Z_H}{P_q(t)}
             =\int M_p(T;t)\,H_*\,\prod_{i=l+1}^{l+j}U_i
                                                    \,d\Pi_{l+j,t}.
             \quad}                                                 \tag{1}
$$
这里 $H=1$ 时使用 $\mathcal Z_0$。证明时先展开两种普通源，共有 $2n$ 枚端点时，按实色配对合并为
$$
    \frac1{n!}\int M_p(T;0)
               \prod_{i=1}^n (sU_i+taB_i+a^2 A_i/2)\,d\Pi_{n,0}.
$$
这用[矩阵切口](../tensor/cut.md)和[同次停留的积分](batch.md#逐项恒等式)，交叉项按两种方向在积分内相等。取 $a$ 的零、一、二阶，剥去所写的 $t$ 幂，再以 $\partial_s^j$ 选出 $j$ 条路。其余全部 $U$ 路求指数级数，恢复最后余图的纵源，由配分比消去得到 (1)。这个计算没有将 $\mathcal Z_A,\mathcal Z_{BB}$ 分别当作单一物理自旋矩。

对物理的整份 $\mathcal Z$ 则有
$$
       \mathcal Z(s,a,T)\longrightarrow
                M(T)\exp\left(sU+taB+\tfrac12a^2 A\right),          \tag{2}
$$
$M(T)$ 是无普通端的极限纯张量形式级数。由[经验矩页的去对角](moment.md#极限的乘积)和[磁链](../tensor/apply.md#结论)，(2) 在 $T$ 中逐阶、在 $t,a$ 的复紧集上一致成立，也可取任意固定次数的导数。$\partial_s$ 在 $t>0$ 使用，偶函数可包括 $s=0$。

## 纯横向矩阵

若 $T e=0$，则 $U_i=1,\ B_i=0$。把前式的 $g$ 端各取 $2l$ 枚共同窗，再对 $s$ 微分 $k-l$ 次，得到
$$
         \lim_R\int M_p(T;t)\prod_{i\in I}A_i\,d\Pi_{k,t}
                           =M(T) A^{|I|},\qquad I\subseteq[1,k].
                                                                    \tag{3}
$$
时间幂仍可用一张非负标量大窗控制，因为任一矩阵乘积的范数不超过各项范数之积。真空的各阶导数的固定高矩也有统一界。确实由条件 Jensen，只需对 $\Pi_{k,t}$ 积分 $D(T)$ 固定偶次幂的余图真空读数，而 (1) 取 $H=1$，再用 (2)，即得与 $k,t$ 无关的格距极限。故[端点经验递推](field.md#先在很多条桥中读出端点)给每个固定系数
$$
     \lim_{k\to\infty}\sup_{t\ge0}\limsup_R
        \int\left|\,[u^n]\left(\frac1k\sum_i A_i(uT)-A(uT)\right)
                    \right|^p d\Pi_{k,t}=0                           \tag{4}
$$
对 $1\le p<\infty$ 成立。再用[大场边缘一致](field.md#大纵场给固定桥数的边缘一致)得到单条有场桥上的有序矩阵积分 = 连续矩阵链，按先格距、再大场取限。极化 $g$ 时两种定向互换，在桥积分内相同。

特别 $N\ge4$ 时可在横向取三色 $Y,Z,W$，势取 $\operatorname{diag}(-u v,0,u v)$，另在一个切口加 $\epsilon\phi$ 乘 $(e_Y-e_W)e_Z^{\mathsf T}+e_Z(e_Y-e_W)^{\mathsf T}$。两种矩阵都在 $Y,W$ 交换算子的正负特征分块下反对角。取 $Y\to Z$ 两端，读 $\epsilon$ 的一次项，就得到前臂有势、后臂无势的真实时间切口。第三个横向颜色起到补迹作用。[借纵源作后臂](splice.md)还把这个公式推广到 $N=3$ 的特定终点。
