# 变尺度旋转和条件响应的许多独立方向

**研究推导，待复核。** 零场三维临界球面模型，$N\ge3$。取[梯度检验](gradient.md)的 $f$ 及牛顿平台。在与 $\operatorname{supp}f$ 分离的固定开立方体 $U$ 内作局部旋转。沿所用平台 $R$，
$$
    A_l=\frac{1}{l^2}\sum_{|x|_\infty\le l}E[z_0\bar z_x],\qquad
    q_R=b_R/g_R.
$$
$A_l$ 有统一上界且 $A_s\lesssim A_l$ 于 $s\ge l$，$A_R\asymp Rg_R$，$q_R\lesssim1$。这里用[滑动红外](../../continuity/endpoint.md#方差单位和场)以及[普通增长 (1)](../twoplane/regular.md#结论)。

## 格点二次型

在格点上令 $\mathscr L$ 为正最近邻 Laplace 矩阵，
$\mathscr E(w)=\sum_{\{i,j\}}(w_i-w_j)^2$。用[有限图变量](conditional.md#有限图)，其中 $f$ 已乘格点单位，$r_i=E[X_i X(f)]$ 用全格二点计算。给支在 $RU$ 内的实表 $\phi$，置
$w_i=\phi_i r_i/\sqrt{g_R}$。允许 $\phi$ 随 $R$ 任意改变。若整数 $1\le l\le R$ 且
$$
                 \|\mathscr L w\|_2^2\le C_* l^{-2}\mathscr E(w),
                                                                    \tag{1}
$$
则
$$
 \boxed{\quad
   \liminf_{\rm vol} E\operatorname{tr}(D L_\phi S L_\phi^{\mathsf T})
        \ \ge\
       \left(c\,\frac{g_R}{A_l}-C b_R\right)\mathscr E(\phi).
       \quad}                                                       \tag{2}
$$
常数允许依赖 $N,U,f$、纪录常数和固定 $C_*$。左边对有限周期图先做条件化，$L_\phi$ 是[反对称邻接差](conditional.md#有限图)，没有把 $D$ 或 $S$ 换成无穷体积的某一种条件角态。每个固定 $R$ 上所有确定表的比较均能同时成立到趋零的二次型误差，因为参与的格点数有限。

由分离磁核和正窗卷积，在 $RU$ 及固定比例的增厚内
$$
    r_i\asymp\sqrt{g_R},\qquad
          |r_{i+e_j}-r_i|\lesssim \sqrt{g_R}/R .
$$
差分只须移到光滑的 $f$ 上。用支撑盒内的离散 Poincaré 界，先正向比较 $\mathscr E(w)$ 与 $\mathscr E(\phi)$，再用倒数函数反向比较，得两者可比。在[两次旋转 (2)](conditional.md#有限图)中取 $v=0$，用 $Y_{\mathscr L w}$ 作测试，则
$$
          E[\widehat W Y_{\mathscr L w}]
                        \longrightarrow \sqrt{g_R}\,\mathscr E(w)
$$
于热力学极限。令 $\lambda(k)=2\sum_j(1-\cos k_j)$。单实色二点谱几乎处处满足
$$
              \widehat G_{\rm lat}(k)
                        \lesssim A_l\big(\lambda(k)^{-1}+l^2\big).
$$
确实由[离轴谱比较](../../infrared/sharpness/extension.md#选择离轴代表)，在 $|k|\asymp 1/t$ 时谱至多 $C t^2 A_t$，$t\ge1$。若 $t\ge l$ 用滑动上界，若 $t<l$ 用盒和单调。远离零频以常数上界吸收。结合 (1)，
$E Y_{\mathscr L w}^2\lesssim A_l\mathscr E(w)$。
由 Cauchy 得到 (2) 的正项，因 $\phi f=0$ 没有磁源接触。

负项来自 $P_R(\phi)$。在所用增厚盒内每条边有 $E Q_{ij}\lesssim b_R$。先把 $j$ 的一根实标签移至 $i$，再用[二荷端界 (1)](../twoplane/envelope.md#分离多点)。具体地 $E Q_{ii}$ 是一个二荷和两枚同平面实际磁窗的三点，二荷离两条磁腿固定正距，付 $C b_R$。两根普通磁腿的距离为 $d$ 时合付 $C g_R (R/(1+d))^{\sigma'}$，$\sigma'<2$，同点亦可取此界。两窗求和及抵消 $g_R$ 后是 $O(b_R)$。这就给出 (2)。

## 固定正比例的方向

若沿列 $R b_R\to0$，则
$$
      \lim_{l\to\infty}\limsup_R q_R A_l=0.                         \tag{3}
$$
事实上若 $\liminf_l A_l=0$，则滑动上界给 $A_l\to0$，另用 $q_R$ 的统一上界。若下极限为正，则 $A_R\asymp Rg_R$ 给 $q_R\to0$。因此取足够大而固定的 $l$，(2) 右侧至少为 $c g_R\mathscr E(\phi)/(2 A_l)$。在 $RU$ 中放边长为 $l$ 且彼此有至少三格间隙的互离小盒。每盒在 $w$ 上放同一个按 $l$ 放大的非零光滑内窗。每份的 $\mathscr E$ 与 $l$ 可比，$\|\mathscr L w\|_2^2\lesssim 1/l$，不同窗的两种平方范数均直接相加。因此取一个固定 $C_*$，它们的线性张成空间都满足 (1)，维数至少 $c_U (R/l)^3$。若 $q_R\to0$，还可直接取 $l=1,\ C_*=12$，此时 (1) 对所有表成立。

## 不用有号差的必要条件

把[平方半径响应 (1)](score.md#将角图差的梯度型改写成平方半径的响应)用到每个单独的小盒。令 $Q$ 为任一上述边长 $l$ 的小盒，$d(i,j)$ 是周期图的格距离，$h_{ij}=\partial_i\partial_j\log H_A$。有
$$
 \boxed{\quad
  \liminf_{\rm vol}\frac1{l^3}\sum_{i\in Q}
     \left(\sum_{j\sim i} E[R_i R_j]
       +\sum_{j\ne i}\min(l,d(i,j))^2
                          E[S_{ij}R_iR_j h_{ij}]\right)
                       \ \ge\ c'\frac{g_R}{A_l}.
       \quad}                                                       \tag{4}
$$
下界只要平台假设，不必 $Rb_R\to0$。确实用该页 (2) 第一式，按本页证明以 $Y_{\mathscr L w}$ 估计，所选单窗给下界 $c l g_R/A_l$。另一侧删去非正的两导数乘积项，且
$|\phi_i-\phi_j|\lesssim\min(1,d(i,j)/l)$，不接触 $Q$ 的项消失。乘上 $l^2$ 再除以体积即得。$R_i$ 在 (4) 中始终表示条件磁响应，不是尺度。

特别地，若 $R g_R\to0$，则 $A_l\to0$，取任意 $l\to\infty,\ l=o(R)$ 时 (4) 左边相对于 $g_R$ 必须发散。若只知 $R b_R\to0$，则相对于 $b_R$ 必须发散。当前还没有此平方半径二阶响应的反向距离矩上界。
