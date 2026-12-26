# 非平凡离开轨道必有低于三的积分项

**条件定理，待复核。** 三维 $\beta_\chi$ 零场自由 XY。在[实际轨道首项](orbit.md)的双侧报告条件以外，允许在基场的一道屏蔽环加真端，并在向小尺度趋近的场上作平坦格表的匹配检验。下文排除**只有无穷远项**的非平凡离开轨道。所需的谱检验因而降回三以下，四次幂门槛只在证明中间使用。输入均在下文列出，尚未在 XY 证明全部条件。

## 轨道及所需的空间估计

设 $P$ 是一份非高斯共形聚点，$1/2<\Delta<1$，每个有界径向谱带有限维。采用[固定表及两张图](weighted.md#设定)的参数，$K$ 充分大但固定。令 $Q$ 为恢复同一固定窗方差的聚点，且
$$
             D(T_{-s}Q)\le C e^{-\sigma s}\quad(s\ge0),\qquad
                                 \sigma>0 .                        \tag{1}
$$
由[单位的逐步比较](jet.md#由恢复方差的距离取得-5)，存在 $c_\infty>0$，使原始幂次归一化族
$$
             Q_s=\operatorname{Law}\big[
               f\longmapsto c_\infty^{-1}\Phi_Q(D_{-s}f)\big]
$$
满足 $D(Q_s)\le C' e^{-\sigma s}$。在此单位下，只采用以下两组输入。

1. 对 $P,Q_s$ 的两图实验具有[扣除后的比较 (2)](weighted.md#设定)所需的逐场条件。具体是[真实匹配预测、重叠区域加权原函数及空环余项](moving.md#实验和额外输入)，基场的预测允许[远处真场 (3)](weighted.md#在保护圈的一端增加远处真场)。指数 $\gamma$ 只在 $[\min(\sigma,1)/2,9/2]$ 取值，允许固定 $\gamma$ 后再令 $s$ 充分大。
2. 在[快轨道的平坦均匀格](remote.md#设定)上，两场都有该文所用的匹配小块屏蔽。只在已扣余差快于四次幂时使用。

这些条件仅涉及实际的单场，**不**在带有远端倾斜的模型上另加假设。第一条中若 $0<\gamma<1$ 且尚未减去任何项，[两侧精度](asymmetric.md)的同一证明直接适用。更一般地，[扣除后的证明](weighted.md)实际只用 $0<\gamma\le9/2$，因为 $\tau=e^{-s/4}\le\epsilon^{100}$ 和 $R=\epsilon^{-5}\le e^{s/2}$ 均只用 $\gamma$ 的上界，$s\to\infty$ 时每个固定 $\gamma>0$ 都有 $\epsilon\to0$。

## 结论

若 $Q\ne P$，存在
$$
                 0<z\le 3-2\Delta,\qquad
           0\ne A\in E^{\rm prim}_{3-z},\qquad C\in E^{\rm prim}_z
$$
及有限组 $C_b\in E_b^{\rm prim}$、$2\Delta\le b<z$，使某个 $\alpha>0$ 满足
$$
   \boxed{\begin{aligned}
       Q_s(F)-P(F)
          &=\sum_{2\Delta\le b<z} e^{-bs} J_{C_b}(F)\\
          &\quad +e^{-zs}
            \left(I_A(F)+J_C(F)
                   +\mathbf1_{\{z=3/2\}}\,4\pi s\,J_A(F)\right)
                   +O_F(e^{-(z+\alpha)s}) .
     \end{aligned}}                                                  \tag{2}
$$
$E_d^{\rm prim}$ 为[实不变标量初级态](orbit.md#设定和结论)，无此能级时取零。$F$ 可为任意固定磁窗乘积，或固定支撑及固定 $C^k$ 界的复指数窗。在 (2) 中，$e^{-zs}$ 这一层不能整个改写为一枚无穷远插入。全部较慢项则可以。特别地 $z<2\Delta$ 时只有 $I_A$。这里没有预设二点正规变化。

## 提高余差的指数

对已取出的有限批项写
$$
 \mathcal P_s=P+\sum_b e^{-bs}J_{C_b},\qquad
       \Lambda_s=Q_s-\mathcal P_s .
$$
取[余差距离](exterior.md#与另一份报告比较) $U(s)$。初始取空和，$U(s)$ 与 $D(Q_s)$ 等价。假设某个 $0<\gamma\le4$ 已有
$$
                           U(s)\le C e^{-\gamma s}.
$$
第一轮可取 $\gamma=\min(1,\sigma)/2$。取 $d=e^{-\gamma s}$，$\epsilon=d^{1/K}$，令 $X_s=(\Lambda_s F_j)_{0\le j\le m}$ 为全表坐标。$F_0$ 的方差差可以非零。按第一条输入，
$$
 \begin{gathered}
         |X_s|\le C U(s),\qquad
              U(s)\le C(|X_s|+e^{-\gamma_+ s}),\\
        \Lambda_s F=w_{X_s}(F)+O_F(e^{-\gamma_+s}),\qquad
                   \gamma_+=\gamma(1+\rho/K).
 \end{gathered}                                                       \tag{3}
$$
其中 $w_X$ 为 $W^+$ 中按全表插值的泛函。取 $M_t$ 为 $W^+$ 上原始时间 $-t$ 伸缩的作用，即 $w_{M_tX}(F)=w_X(D_{-t}F)$。由 $\Lambda_{s+t}(F)=\Lambda_s(D_{-t}F)$，有
$$
                  X_{s+t}=M_t X_s+O(e^{-\gamma_+s}),
                                          \quad 0\le t\le 1 .       \tag{4}
$$
因为这里完全线性换元，既保留了单位坐标，也没有新增的二阶余量。

在
$$
       \gamma(1+\rho/(3K))<\gamma'<
                               \gamma(1+2\rho/(3K))
$$
中选一枚避开有限谱的数。按[有限维求和](orbit.md#有限维求和)，
$$
        X_s=\sum_{\gamma\le b<\gamma'}
                   e^{-bs}(v_b+s L_bv_b)+O(e^{-\gamma's}).
                                                                    \tag{5}
$$
这里 $L_b^2=0$，仅在 $b=3/2$ 的正指数块可以非零。未商去的零指数块可能有 Jordan 项，由 $X_s=O(e^{-\gamma s})$ 已无贡献。证明只须对 (4) 的整数时刻各作一次几何求和，然后用紧的分数步恢复实时间。

由 (3)，(5) 同时给所有指定测试的展开。按不同幂及同幂的不同对数次数依次取极限，每个系数都保留真场的平移及内外正交不变性。由[径向分类](orbit.md#消去无穷远的后裔)，正指数 $b$ 的括号必为
$$
                 I_{A_b}+J_{C_b}+
                  \mathbf1_{\{b=3/2\}}\,4\pi s\,J_{A_b}.
$$
这里没有磁单位项。若某一层不能改写为纯无穷远项，取这种层的最小 $b$ 为 $z$，即得 (2)。确实该层必有 $A_b\ne0$，其能量 $3-z\ge 2\Delta$。谱隙或 $\gamma'-z>0$ 给严格余量。

否则，将 (5) 中的所有项作为纯 $J$ 加入 $\mathcal P_s$。这些项的初级态能量都至少 $2\Delta>1$，且小于 $\gamma'<9/2$。每次只减去无穷远泛函，未在 $Q_s$ 的真实概率上作减法。新的有限表坐标为 $O(e^{-\gamma's})$。下面说明相同指数在**新距离**上也成立。

首先由 [远端二阶界 (1)](exterior.md#真场和报告)及 $a>5$，新距离至多为
$$
                 U(s)+C\sum_{\gamma\le b<\gamma'}e^{-bs}
                              \le C'e^{-\gamma s}.
$$
因此以新的 $\mathcal P_s$、旧的 $\gamma$ 再用一次 (3)，即得新距离 $O(e^{-\gamma's})$。这一步避免把光滑测试上的估计直接当作任意短表的 Hellinger 控制。以后把 $\gamma$ 改为 $\gamma'$ 继续即可。

## 终止

每轮把 $\gamma$ 至少乘 $1+\rho/(3K)>1$。全部参数中 $K,k,a,\rho$ 以及 $W^+$ 可一直固定，只有估计常数和有效的起始时刻改变。若没有出现 (2)，有限轮内新距离就有严格大于四的指数。由第二条输入及[扣除后的快轨道排除](remote.md)，$c_\infty^{-1}\Phi_Q$ 与 $P$ 同律，按原来共同的方差单位有 $Q=P$。这与反设矛盾，证得 (2)。

## 全格距的一个充分条件

若有[二点正规变化](../axis/prediction.md)或者直接知道全部聚点有同一二点，则 $c_\infty=1$。于是 (2) 的每一项在二点上为零。当 $z\ne3/2$ 时有
$$
            \mathcal S(3-z)\lambda_A+\lambda_C=0 ,
$$
当 $z=3/2$ 时 $\lambda_A=\lambda_C=0$，详见[两磁腿检验](orbit.md#只剩哪几种正指数)。因此只要对 $d\in[2\Delta,3)$ 非空不变能级有
$$
  \begin{array}{ll}
    \lambda\colon E^{\rm prim}_d\to\mathbb R \text{ 单射},\\
    E^{\rm prim}_{3-d}=0 \text{ 若 } d\ne3/2,
  \end{array}                                                        \tag{6}
$$
就不可能有非平凡的 (1)。实际只须两磁腿方程的解能使 (2) 中相应层改为纯无穷远项。相较[首次轨道的检查范围](orbit.md#通到全格距)，现在不检查能量大于三的无穷远方向。

最后在聚点集上再施以[中性响应或指数轨道](alternative.md)的输入。若
$\ker(\lambda|_{E_3^{\rm prim}})\subset\ker\mathcal V$，则二点正规变化排除其中的中性响应。对所得离开轨道只须有本页两条空间输入，(6) 又将其排除。故获得[全格距收敛、非零正归一化的子列分类和临界指数](../normalization.md)。例如，若 $0<d\le3$ 的不变非真空标量初级态总共只有一维，且能同两磁腿耦合，上述谱条件均成立。这里只把问题减到这些前件，未证明 $\beta_\chi$ 有这样的共形基场、公共二点、实验屏蔽、加权原函数或谱结构。
