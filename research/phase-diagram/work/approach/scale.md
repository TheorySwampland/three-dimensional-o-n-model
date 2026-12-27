# 按无场定向二荷选场，允许同时平移两个普通键

研究推导，待复核。三、四分量，正紧温区。设一列各向同性 $\beta$ 上 $m_*(\beta)>0$ 且 $m_*(\beta)\to0$。取其 $+X$ 纯态，记
$$
             A_*=\nu_X(X_0^2-Y_0^2),\quad u_*=A_*^{1/4},\qquad
             b_*=\nu_X(X_0X_e-Y_0Y_e)\asymp A_* .
$$
对任意 $d>135/7$，取
$$
          |\kappa-\beta|+q\le C u_*^{d-1},\qquad q\ge0.
$$
则
$$
 \boxed{\quad
     m_*(\kappa)>0,\qquad \frac{A_{\kappa,*}}{A_*}\to1,
                  \qquad \frac{b_{\kappa,*}}{b_*}\to1 .
             \quad}                                                \tag{1}
$$
若 $q>0$，无场活动、被动强度 $(\kappa+q,\kappa)$ 的任意偶周期聚点还满足
$$
 \boxed{\quad
     E a_0-\nu_X a_0=o(A_*),\qquad E T-\nu_X T=o(A_*),
             \quad}                                                \tag{2}
$$
其中 $a_0,T$ 是[单点平方与活动真边](flat.md)，右侧纯态仍取原温 $\beta$。尺度中没有附加的 $m_*/u_*$ 因子。特别，若右侧有限退序点为 $\alpha$，沿左方有序点 $\beta\uparrow\alpha$，
$$
              A_*(\beta)=o\big((\alpha-\beta)^{4/(d-1)}\big)
                 \qquad (d>135/7).
$$
后式是必要条件。没有用它推出退序点不存在。

## 选取真实场

取 $135/7<d_1<d_2<d$。选 $s>0$ 使得
$$
                    s/M_\beta(s)=u_*^{d_2-1}.
$$
左边从零连续出发，$s=1$ 时至少一，所以可取 $s\le u_*^{d_2-1}$。这使磁化率直接成为 $u_*^{1-d_2}$。又 $A_\beta(s)\ge A_*$，$M_\beta(s)\to0$ 由[全温区撤场模](../anisotropy/oblique.md)。因而
$$
             s=o\big(M_\beta(s) A_\beta(s)^{(d_1-1)/4}\big),
$$
由[二荷相对值](plateau.md)得 $A_\beta(s)\sim A_*$。

从 $\beta$ 到 $\kappa$ 同改两键，再只增加活动键到 $\kappa+q$，全程保持 $sX$。由[磁化倒数的路径估计](../stream/displace.md#只在途中加活动场)，$M/M_\beta(s)\to1$ 一致，因总长度乘起始磁化率是 $O(u_*^{d-d_2})$。仍先固定参数走有限周期，随后取体极限。

## 二荷和真边的变化

[活动增键微分式 (4)](flat.md#在另一根方向放一枚较大的场)也适用于各向同性温度路径，并可对每个 $XX$ 或 $YY$ 近邻观测使用右端
$$
       C\left[S(A_{00}+A_{0e})+\sqrt S+S^2/V\right],
       \quad A_{ij}=E^s(X_iX_j-Y_iY_j),\quad S=M/s.               \tag{3}
$$
具体地，按[正交两键的逐项分解](../relink/orthogonal.md#逐项比较)，每一项由同号二荷的协方差及两个空轴的跨组配对控制。后者每行只付横向二点平方和。前者把第一组也极化成 $f=e_0,e_e,e_0+e_e$ 的单窗，使用[子式逐行式](../center/factor.md#子式)，对第二组求和，第一项按全局转动只付 $C M E^s\operatorname{Re} z_f^2/s$。在活动增键段不用额外的空轴配对。$A_{0e}\le C A_{00}$ 在各向同性路径由[近邻移动](../disorder/duration.md#确定一次矩)，活动增键段也可以直接对 $A_{0e}+A_{00}$ 同时用 (3)。行和估计不要求近邻热导数同号。

起始 $A_{00}+A_{0e}=O(A_*)$。全段长度乘 $S$ 趋零，乘 $\sqrt S$ 是 $o(u_*^4)$。故 Gronwall 给出 $A_{00}$、$A_{0e}$、$E^s T$、$E^s a_0$ 比起点的变化均为 $o(A_*)$。特别 $A_\kappa(s)\sim A_*$，又 $s/M_\kappa(s)\sim u_*^{d_2-1}$，再用 $d_1$ 的[二荷相对值](plateau.md)即得 $A_{\kappa,*}\sim A_*$ 和 $m_*(\kappa)>0$。

## 最近邻与撤场

在各向同性 $\beta$ 或 $\kappa$ 上，从零场定向到场 $s$，单点二荷的变化由[二荷相对值的幂余量](plateau.md#上方的场)至多为 $C u_*^{4+\eta}$，其中 $\eta>0$ 固定。由[共同场根比较](star.md)取 $k=\lceil C_0\log(1/u_*)\rceil$，$C_0$ 充分大，最近邻二荷的变化为 $o(A_*)$，两个方向的最近邻读数也分别有同样的上界。因为 $XX$ 增而 $YY$ 减，后者可由该页的 $T_P,T_Q$ 组合读出。结合 (3) 即得 (1) 的最近邻式。

最后在零被动场，$q>0$ 的活动平方和真边均值均不低于 $\kappa$ 的活动定向值，亦不高于同一易面图加场 $s X$ 后的读数，见[两侧定标](flat.md#两侧定标)。刚才已把两端都定到 $\beta$ 的定向值加 $o(A_*)$，故有 (2)。若距离 $\delta$ 的零磁化点存在，则对任何固定 $C$，不能沿子列使 $\delta\le C u_*^{d-1}$，由此得到文首必要条件。
