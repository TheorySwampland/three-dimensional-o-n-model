# 任意一组场端与一组观测点

**有限图推导，待复核。** 取连通有限铁磁 XY 图，在若干点施加同一方向的非负场 $h\ne0$。可以把一点的场拆成带标号的几组。令 $0\le f\le1$ 是各组上的权，$d$ 是相应加权的场，即第 $x$ 点各组场强乘各自的 $f$ 后相加。写
$$
  m_i=\langle X_i\rangle_h,\quad
  U_i=\langle\cos2\theta_i\rangle_h,\quad
  U_i'=\left.\partial_t\langle\cos2\theta_i\rangle_{h+td}
                                       \right|_{t=0},\quad
  L_{ij}=\langle\sin2\theta_i\sin2\theta_j\rangle_h,\quad
  P_{ij}=\langle\sin2\theta_i\sin\theta_j\rangle_h .
$$
取任意非负点权 $w$，用[两种接合](response.md#取样与二次量)的 $S_i,T_i$。对任意包含对角线、关于交换两端对称的近对集 $\mathcal N$，定义
$$
 \begin{aligned}
   \mathcal A &=\sum_x d_xm_x,\\
   Q &=\sum_{(i,j)\in\mathcal N}w_iw_j E S_iS_j+
                 \sum_{(i,j)\notin\mathcal N} w_iw_j L_{ij}^2,\\
   D &=\sum_i w_i^2 U_i^2
           +\sum_{i\ne j} w_iw_j U_iU_j L_{ij}
                        \min\left\{1,\frac{2P_{ij}}{U_i m_j}\right\}.
 \end{aligned}
$$
则有绝对常数 $C$ 使
$$
 \boxed{\qquad
     \sum_i w_i (U_i')^2
                       \le C\sqrt{\mathcal A(Q+D)} .
       \qquad}                                                      \tag{1}
$$
因而采用 $\sum_i w_i U_i^2=1$ 的归一时，只需令实际这组场端的 $\mathcal A$ 乘局部误差 $Q+D$ 趋于零，就能得到二荷对数导数的平均小量。也可以保留下面 (4) 中的 $E B_f$ 代替 $\mathcal A$ 对重复配偶的计数。

## 观测端的方差

取 $S=\sum_i w_i S_i,\ T=\sum_i w_i U_i T_i$。记 $C_{ij}=\langle\cos2\theta_i\cos2\theta_j\rangle_h$，置
$$
   \mathcal C=\sum_{ij}w_i w_j U_i U_j(C_{ij}-U_iU_j).
$$
[交点二次式 (3)](../conductance/square.md#有限图)同时给
$$
   E\operatorname{Var}(S\mid n)+2Q_*\le 3Q,\qquad
   Q_*=E\sum_{\gamma\ne\eta}I_{\gamma\eta}^2,\qquad
   I_{\gamma\eta}=\sum_i w_i R_{\gamma,i}R_{\eta,i}.
$$
给定 $n$ 的均值部分的协方差为
$C_{ij}^2-L_{ij}^2-U_i^2 U_j^2\le2U_iU_j(C_{ij}-U_iU_j)$，见[两种局部取样](../conductance/variance.md#两种局部取样)，这里用的是
$0\le C_{ij}-U_iU_j\le L_{ij}$。因此
$$
       \operatorname{Var}S\le 2\mathcal C+3Q,\qquad
       \operatorname{Var}T\le \mathcal C/2 .
$$
第二式直接把[两种接合的比较 (4)](response.md#取样与二次量)乘 $w_iw_jU_iU_j$ 求和。

对 $i\ne j$，[三条不同开迹](response.md#两次连接的余项在正弦中完全相同)给
$$
    U_i C_{ij}-E S_i T_j
       =U_i L_{ij}-2E\sum_\gamma J_{\gamma,i}R_{\gamma,j}R'_j
       \le U_i L_{ij}\min\left\{1,\frac{2P_{ij}}{U_i m_j}\right\}.
$$
为核对下标，写 $V=\langle z_i^2z_j\rangle_h,\ W=\langle z_i^2\bar z_j\rangle_h$。在[同层与跨层接合 (5)](../conductance/crossing.md#将两份配对同时标记)的有限图证明中，令 $A=2i+j,\ B=-2i+j$，则
$v_A(j)=U_i/V,\ v_B(j)=U_i/W$。得到 $2E\sum_\gamma J_{\gamma,i} R_{\gamma,j}R'_j\ge (V/W)U_iL_{ij}$，再用 $W-V=2P_{ij}$ 和 $W\ge U_i m_j$。在 $i=j$ 只需 $U_i C_{ii}-E S_i T_i\le U_i$。于是 $\operatorname{Cov}(S,T)\ge\mathcal C-D$，从而
$$
                    \operatorname{Var}(S-2T)\le3Q+4D .               \tag{2}
$$

## 只动所选场端

每枚场边副本 $a$ 继承本组的 $f_a$。记两套实际端点匹配共有的无序标号对集为 $\mathcal B$，置
$$
     B_f=\sum_{\{a,b\}\in\mathcal B} f_a f_b,\qquad
     p_{ab}=\Pr(a\leftrightarrow b\mid n).
$$
这里 $p$ 取单层的互配概率。按[两场强的交替圈](../antibubble/cycle.md#双份图及交替圈)，
$$
     \frac{Z(h+td)Z(h-td)}{Z(h)^2}
        =E\prod_{\Gamma}\left(1+t^{|\Gamma|}\prod_{a\in\Gamma} f_a\right).
$$
因为 $f$ 只在选为第二色的场端出现，等式对分组的场腿逐份成立。令 $p(t)=\log Z(h+td)$。比较两边取对数后的二次及四次系数，舍去非负的长度四交替圈，得
$$
    E B_f=p''(0),\qquad
    \operatorname{Var}B_f\le E\sum_{\{a,b\}\in\mathcal B}f_a^2 f_b^2
                  +p^{(4)}(0)/6\le C\mathcal A .                    \tag{3}
$$
末步用 $p'(0)=\mathcal A$ 及 $\Re p'(t)\ge0$ 于 $|t|<1$。确实 $d\le h$，由[右半平面界](../../lee/slit.md#复场的一致有界性)，所有源都严格正时 $\Re p'$ 是各荷变量对数导数实部的非负和。允许有零场点时先加小正常数，取极限用 Hurwitz 和 $Z(h)>0$。把 $p'$ 在半径 $1/2$ 上的实部作 Fourier 展开，或用半平面到圆盘的变换，即得 $p''(0),|p^{(4)}(0)|\le C\mathcal A$。

令
$$
         A_f=2 E\sum_{\gamma:\,\partial\gamma=\{a,b\}}
                   f_a f_b p_{ab}\sum_{\eta\ne\gamma} I_{\gamma\eta} ,
$$
其中对每条迹只计一次。按[交点补配 (1)](../conductance/contact.md#交点上的两次配对)，
$$
       2 A_f=E\sum_{\gamma\ne\eta}
            I_{\gamma\eta}\sum_{a\in\partial\gamma,\ b\in\partial\eta}
                                            f_a f_b p_{ab}.
$$
故
$$
                       A_f^2\le 2 Q_* E B_f .                       \tag{4}
$$
确实括号内的平方由四倍各项平方和上盖。对有序迹对合计，各有序标号对至多一次，再用
$E\sum_{a\ne b} f_a f_b p_{ab}^2=2 EB_f$。

## 二阶系数

记 $U_i''$ 为与 $U_i'$ 同参数的二阶导数。按[二次谐波的场强导数 (3)](../conductance/contact.md#二次谐波的场强导数)，现在有
$$
  \operatorname{Cov}(S,B_f)
         =\sum_i w_i[ U_i U_i''-(U_i')^2]+4 A_f .
$$
具体地，取两份物理角的场为 $h\pm td$。插入 $\cos 4\delta_i$ 时，每次选择的两枚第二色场腿 $a,b$ 带 $f_a f_b$，故原证明中的同条、异条及重配计数都按这同一个因子加权。物理均值为 $U_i(h+td)U_i(h-td)$。另由[两层各一枚二腿标记 (9)](response.md#取同一对端点的系数)，
$$
      \operatorname{Cov}(T,B_f)\ge
                         \tfrac12\sum_i w_i U_i U_i'' .
$$
此处只用 $f_a f_b\ge0$。合并两式得
$$
      \sum_i w_i(U_i')^2\le4A_f-\operatorname{Cov}(S-2T,B_f).
$$
应用 (2)–(4) 与 Cauchy 即证 (1)。

## 齐次场的一处简化

在[齐次磁化选场](selection.md)中，可直接取 $f=1,\ w_i=1$，$\mathcal A=Vhm$。若 $q\to0$ 且[横向二荷行和有界](../pulse/bound.md)，则
$$
          Q+D=o(VU^4/(hm)).
$$
逐项即[两种接合之差 (3)–(6)](response.md)的近远估计，取 $\mathcal N$ 为距离至多 $s$ 的点对。故 (1) 直接给同一二荷斜率结论，省去[同终点的交替访问](../conductance/alternate.md)与[交点分支下尾](../antibubble/tail.md)。局部四次矩及[跨层接合的混合矩](../conductance/crossing.md#将两份配对同时标记)仍在使用。
