# 固定整数弦的角流投影与严格方向增量

**研究推导，待复核。** 取[正向键流](noether.md)的临界自由 XY，假设 W。写 $J_i$ 为连续内部流，$j_i$ 为正向原格键，$j_i^\circ=(j_i+\tau_{-e_i}j_i)/2$。记 $G(\xi)=E[s_0\cdot s_\xi]$。本页处理格步数固定的弦，也给出一步方向增量的严格双边界。

## 结论

以 $P_{\det}$ 表内部 $O(2)$ 行列式投影。对空间坐标反号群定义
$$
        \Pi_i X=\tfrac18\sum_{\epsilon\in\{\pm1\}^3}
                        \epsilon_i\,\epsilon X,
$$
其中 $\epsilon X$ 只对位置施行相应的坐标反号。有一份平移不变的实线性泛函 $\Lambda_i$ 定义在所有有界局部实读数上，使
$$
      a^{-2}\Pi_i P_{\det} X\longrightarrow \Lambda_i(X) J_i
                                                                    \tag{1}
$$
在任意有限个互离槽以及磁点、真流及[已定标应力](unit.md)的混合核中成立，含任意固定阶位置差商。$\Lambda_i(j_i)=1$。令
$$
          F_i(\xi)=\Lambda_i(\det(s_0,s_\xi)).
$$
则 $F_i$ 关于第 $i$ 坐标为奇，关于其余坐标各偶，并有
$$
 \boxed{\begin{aligned}
     F_i(\xi+e_i)-F_i(\xi)&\asymp (1+|\xi|)G(\xi)>0,\\
     |F_i(\xi)|&\asymp |\xi_i|(1+|\xi|)G(\xi),\qquad
                  \operatorname{sgn} F_i(\xi)=\operatorname{sgn}\xi_i .
 \end{aligned}}                                                     \tag{2}
$$
常数与 $\xi\in\mathbb Z^3$ 无关。特别对每个固定 $k\ge1$，有
$$
       a^{-2}\frac{\det(s_x,s_{x+k e_i})}{F_i(k e_i)}
                        \longrightarrow J_i,\qquad F_i(e_i)=1/\beta_\chi .
                                                                    \tag{3}
$$
此式可与[任意中间长度](splitting.md)逐槽混用。推广到任意固定方向时 (1) 只断言相应空间投影的结果。下面先取得可变支撑的一致余幂，再用一次镜面折叠定号。

## 单分量的有号泛函

用[预测和单镜记号](splitting.md#直接的原格单位)。先取 $X=\Pi_iP_{\det}X$，支在 $Q_r$，$r\ge1$。记 $\|X\|_{(r)}=r^2m_r(X)$。由[二次传递 (3)](splitting.md#预测的二次传递)有 $\|X\|_{(L)}\le C\|X\|_{(r)}$，$L\ge r$。固定 $k\ne i$，令
$$
         \ell_n(X)=\frac{E[X j_i^\circ(ne_k)]}
                          {E[j_i^\circ(0)j_i^\circ(ne_k)]}.
$$
分母乘 $n^4$ 趋于 $C_J>0$。给两槽各取半径 $\lfloor n/32\rfloor$ 的预测，[两盒切口](../xy-cft/screen/period.md)给 $|\ell_n(X)|\le C\|X\|_{(r)}$，要求 $n/r$ 充分大。断言
$$
     \|X-\ell_n(X)j_i^\circ\|_{(n)}
               \le \omega(n/r)\|X\|_{(r)},\qquad \omega(t)\to0 .       \tag{4}
$$

取任意 $n/r\to\infty$，非零时按 $\|X\|_{(r)}=1$ 归一。$Z_n=n^2 X$ 支在 $Q_{o(n)}$ 且对每个固定小 $u>0$ 在 $\lfloor un\rfloor$ 处有 $C u^{-2}$ 的预测界。由[分离核紧性 (3)](../xy-cft/stress/visitor.md#混合分离核)及[磁可见能带](../xy-cft/stress/energy.md#谱截断)，抽出一列，其对全部分离磁词的配对由磁径向空间中能量 $\le2$ 的向量给出。此处所需 $B>0$ 由 [X627](../xy-cft/oddgain/fixed.md#真应力)给出。该向量有相同的内部及坐标反射号。内部两色各奇，故能量至少 $2\Delta>1$，[径向降元](../xy-cft/stress/radial.md#截能生成元)都消去它。空间标量及赝标量分别对三张坐标镜全偶及全奇，均被 $\Pi_i$ 排除。酉界只余维二自旋一的守恒初级，由[逐场分类](../xy-cft/oddgain/conserved.md)只能为 $cJ_i$。

于是 $Z_n-c n^2j_i^\circ$ 对全部互离磁词不可见，预测次数至多二。用[低次消去 (4)](../xy-cft/screen/low.md#对完整原格测试恢复)，其四臂门槛严格大于二，H 和单盒 P 的来源见[原格输入](noether.md#由磁场锁定全部混合核)。得到对每个固定 $b>0$ 都有 $m_{\lfloor bn\rfloor}(Z_n-cn^2j_i^\circ)\to0$。取 $b=1/32$ 及两盒切口得 $\ell_n(X)\to c$，再取 $b=1$ 得 (4)。预测为零时由二次传递和两盒切口直接得到。若 (4) 无统一模，取失败列便有矛盾。

取固定整数 $K$ 使 $\omega(K)<1/2$，令 $r_j=K^j r$，$X_0=X$，
$$
             X_{j+1}=X_j-\ell_{r_{j+1}}(X_j)j_i^\circ .
$$
则 $\|X_j\|_{(r_j)}\le 2^{-j}\|X\|_{(r)}$，减去的系数绝对可和，其和记 $\Lambda_i(X)$。由二次传递控制 $r_j\le L<r_{j+1}$ 及系数尾，某个 $\eta>0$ 给
$$
 \boxed{\begin{aligned}
   |\Lambda_i(X)|&\le C r^2m_r(X),\\
   L^2m_L(X-\Lambda_i(X)j_i^\circ)
                  &\le C(r/L)^\eta r^2m_r(X)\qquad(L\ge r).
 \end{aligned}}                                                     \tag{5}
$$
两盒切口又给 $\ell_n(X)\to\Lambda_i(X)$，故它与起始半径、所用 $k\ne i$ 及 $K$ 无关，并保持线性。一般 $X$ 以 $\Pi_iP_{\det}X$ 的值定义 $\Lambda_i(X)$，第一行仍成立，因投影不增加 $m_r$。这给 (1) 的逐槽替换，用[多槽及差商](splitting.md#多枚及位置差商)即可。与应力共用时，可先在每个应力槽用[固定基准的慢缩宽替换](../xy-cft/stress/ratio.md)再与正向流混用，或按[混合核的开集识别](../xy-cft/stress/visitor.md#混合分离核)逐个识别，反射平方由各自预测界控制。

## 去掉远端的居中

给定固定 $X$，$Y=P_{\det}X$ 均值为零且内部同时反号偶。由[两阶幂 (1) 和完整外预测 (3)](../xy-cft/aperture/kernel.md#完整外部预测)，某个 $\alpha>0$ 给 $m_L(Y)\le C_X L^{-1-\alpha}$。因此对任意固定平移 $u$，
$$
       m_L(\tau_u Y-Y)\le C_{X,u}L^{-2-\alpha},
$$
只须先按两盒切口取得 $t_h(Y)\le C_X h^{-1-\alpha}$，再用[单镜位移 (5)](../xy-cft/oddgain/mirror.md#大值先作稀疏平移平均)与[传递 (11)](../xy-cft/screen/crossbox.md#任意幂的传递)。代入 (5) 第一行并送 $L\to\infty$ 即得 $\Lambda_i$ 的平移不变性。特别 $\Lambda_i(j_i)=\Lambda_i(j_i^\circ)=1$。坐标反号律直接来自 $\Pi_i$。

对一般固定 $X$ 还有
$$
    \Lambda_i(X)=\lim_{n\to\infty}\frac{n^4}{2C_J}
                \sum_{\epsilon=\pm1} E[X j_i(\epsilon n e_k)],
                          \qquad k\ne i .                            \tag{6}
$$
先把远端换成 $j_i^\circ$，误差乘 $n^4$ 为 $O_X(n^{-\alpha})$，由 $m_L(Y)$、[键的居中差 (4)](splitting.md#从居中反演奇部回到一条有向弦)及两盒切口，内部投影因远端的字符可直接作。对居中流，两个远端的平均正好将 $Y$ 投到 $\Pi_i$，所以 (6) 成立。保留两个方向的平均免去了对 $X$ 的额外镜面对称要求。对固定 $\xi=k e_i$，原弦居中后已经具有 $\Pi_i$ 的字符。居中差有上面的严格余幂，故 (3) 的分离结论只待定号。

## 每一个整数步的严格增量

令 $M$ 反射 $i$ 坐标的半整数面 $1/2$，按[正向键折叠](../ising-iii/current.md#有限盒中的正性与总和)在右侧取
$$
       U_x=(s_x+s_{Mx})/2,\qquad V_x=-R(s_x-s_{Mx})/2 ,
       \qquad R(v_1,v_2)=(-v_2,v_1).
$$
正向穿面流为 $2\beta_\chi(U^1 V^1+U^2 V^2)$。对固定的右侧两点 $x,y$，存在 $c_{x,y}>0$，使充分远的任意切向格向量 $b$ 满足
$$
           E[U_x^1 V_y^1 j_i(b)]
                    \ge c_{x,y} E[j_i(0)j_i(b)] .                   \tag{7}
$$

给出 (7) 的局部比较。在镜像自由盒中折叠，固定一个包含 $x,y,e_i$ 的右侧连通块，$b+e_i$ 留在块外。成对相互作用按四个坐标 $U^1,U^2,V^1,V^2$ 的同色边作非负幂展开，穿面因子只依赖振幅。给定绝对值后单点符号均匀于乘积为一的八元群，故单点积分在四次数同奇偶时严格正，其余为零。外端插入是同样的正系数和。

按[固定块接根](../xy-cft/mirror/fixed.md#两块只留一枚根)只处理内块。固定外边重数及切边每个坐标的奇偶表。将切边次数降至零或一，外部单点积分只增，原切边系数按奇偶求和至多为新系数的固定倍。右端的内块积分至多为常数。若非零，切边的总符号字符必等于 $U^1V^1$，因为 $U^2V^2$ 与它同字符。在左端，把每个奇端口和 $U_x^1,V_y^1$ 沿各自坐标的内部路径接到同一根。非根点次数逐色皆偶，根点总字符平凡，得到严格正的内块积分。切边奇偶表只有有限个，故含阶乘代价的正下界统一。所选项的外重数和切边奇偶均可读回。求和、除同一配分、送镜像盒至全格即证 (7)。

由 (6)、(7) 及远端真流正的切向二点系数，有 $\Lambda_i(U_x^1 V_y^1)>0$。取 $x=(l+1)e_i$，$y=e_i+t$，$l\ge0,\ t\cdot e_i=0$。内部投影将 $s_u^1s_v^2$ 换成 $\det(s_u,s_v)/2$。展开四项并用平移不变性和坐标奇性，
$$
       \Lambda_i(U_x^1 V_y^1)
           =\tfrac14\big(F_i((l+1)e_i+t)-F_i(l e_i+t)\big).
$$
这给所有整数步的严格递增，包括第零步。负半轴由奇性得出，(3) 的正号随之成立。

## 严格增量的大小

写 $z_R=z(1/R)$。对任意固定多指标 $\alpha$，记 $\nabla^\alpha$ 为 $\xi$ 的单位格差分。在 $0<c_1\le|\xi|/R\le c_2$ 上一致有
$$
 \boxed{\quad
       z_R^2 R^{|\alpha|-2}\nabla^\alpha F_i(\xi)
          =\frac1{2\pi C_J}
             \partial^\alpha\!\left(x_i|x|^{1-2\Delta}\right)
                                \big|_{x=\xi/R}+o(1).
       \quad}                                                       \tag{8}
$$
对 $\alpha=0$，用 (5) 第一行及[移动点裂 (1)](splitting.md#直接的原格单位)，取例如 $L=\lceil|\xi|\rceil^2$，有 $\Lambda_i(K_\xi)=\xi_i/|\xi|+o(1)$。代入 $C_{J,n}\to C_J$ 及 $z_R^2 G(\xi)=2|\xi/R|^{-2\Delta}+o(1)$ 即得。对任意阶，取 $r=\lceil C_0R\rceil$，$C_0$ 固定充分大，(5) 及[两腿各作差分 (4)](../xy-cft/stress/shortleg.md#先对每腿作差分)给
$$
  |\nabla^\alpha F_i(\xi)|
     \le C r^2 m_r\big(\det(s_0,\nabla^\alpha s_\xi)\big)
     \le C_\alpha R^{2-|\alpha|}/z_R^2 .
$$
最后一项是在两端各用半径 $cR$ 的小盒作预测，再在大盒中切两个小盒。所有阶的局部一致界给逐阶相对紧性，高一阶界给等度连续，离散分部求和把极限逐一识别为零阶核的导数。这就证明 (8)。

在单位球上，第 $i$ 方向的导数为 $1+(1-2\Delta)x_i^2\ge2-2\Delta>0$。取 $R\sim|\xi|$，结合全部有限距离的严格递增即得 (2) 第一行。若 $|\xi_i|\ge|\xi|/2$，第二行由 (8) 的零阶及有限距离严格正性直接得到。否则从第 $i$ 坐标零处累加第一行，所有距离与末端可比，由[全尺度幂](../xy-cft/aperture/kernel.md)得所需一致常数。这是内部角流的方向定号。应力的内部单态不具备 (7) 用的符号字符。
