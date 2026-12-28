# 校准磁点矩后的磁速度有正二次项

**原格推导，待复核。** C131 取 [Ca7](../calibration/common.md#固定坐标) 的同一基点 $Q$、同一实际轴及点矩坐标 $x^\sharp$，$\mathcal J=J_0^x$ 为三次磁层到固定检测柱的基点一次响应，$B=D_y\mathcal M_0(0)$ 为固定磁点矩的方阵。$V_i$ 是时刻 $t_i$ 的完整三次物理速度，$w_i$ 是包含两端指数尾的完整速度包络。记 $\ell=\log b$，一步磁柱漂移的解析替代为 $f$。从 $i-k$ 的实际字母层取 [C126](leg.md#参数和两种余量) 的共同设置，故 $t(R)=t_i$，$R=b^k\asymp d^{-\alpha}$。采用 [C123](remnant.md#同方向) 中与 $y^-=[R_z^{-k}]_{\le N}(y_i^\#)$ 对应的局部权。$a=d^{\gamma+o(1)}$、$v_*$ 由同层的绝对活动确定。$P_{\rm m}$ 为全部三次实对称层上的磁投影。

## 结论

沿所用的任一反例列及已取定的方向子列，
$$
  \boxed{\qquad
       P_{\rm m}V_i =
          \frac1\ell\,\mathcal J^{-1} f(x^\sharp_i)
         +2\pi a^2 P_{\rm m}\mathcal C(v_*,v_*)+o(w_i+a^2).
       \qquad}                                                      \tag{1}
$$
空磁层时所有磁坐标省去。更准确地，在 [Ca5](../calibration/actual.md#结论) 的共同滤波中加入 C127、C129、C130 的有限组消去式，则对于 Ca6 原测量差 $D^{\rm obs}_j$，有
$$
 \boxed{\qquad
     \left.\Pi(E)D^{\rm obs}_j\right|_{j=k+n}
               = 2\pi n\ell\,a^2 B\mathcal J
                            P_{\rm m}\mathcal C(v_*,v_*)+o_n(a^2).
          \qquad}                                                  \tag{2}
$$
$n$ 可取任意固定整数。尤其这一步不损失 $o(w_i)$。式 (1) 的 $o(w_i)$ 只在把真实磁点矩的有限差换成速度时出现。

## 图正交补中的两份坐标

取 [C125](potential.md#结论) 中的 $U_s(\beta,u)=I_s\beta+J_su$，$I_s$ 来自 [Ga16](../gas/matrix.md#由磁输入取一份图) 的磁模板，$J_s$ 来自 [Ga20](../gas/slot.md#选与模板图正交的代表) 的实际单位距两点正交补。这里 $J_s$ 按非磁坐标标号，与 C129 的 $J_h$ 无关。$M=\mathfrak B_3(Z^0_{t_i})$。在 $S=R b^n$ 写
$$
          z_3(S)=U_S(m_S,u_S),\qquad
             z_3(S)=\lambda_{3,S}\left(S^3 r_0-
                 \tfrac12 S^3 A_0\sum_{v\ne0}\theta(v/S)A_v\right).
$$
$U_s\to1$，$u_S/a\to v_*$，$m_S=o(a)$。由 C123 (6)，
$$
 \begin{aligned}
       z_3(S)&= T_3(R,n\ell) z_3(R)
            -2\pi n\ell\,a^2\mathcal C(v_*,v_*)+o_n(a^2),\\
       U_S^{-1}T_3(R,n\ell)U_R
            &=\exp(-n\ell U_R^{-1} M U_R)+O_n(d^{\gamma+\eta}).
 \end{aligned}                                                       \tag{3}
$$
第二行由固定步矩阵指数和 $U_S-U_R=O_n(d^{\gamma+\eta})$。后一误差与 $z_3(R)$ 相乘是 $o(a^2)$。

令 $C_{\rm m}=P_{\rm m}\mathcal C(v_*,v_*)$。按 [Ga16 末段的 Gram 对称](../gas/matrix.md#从有限倍率读回矩阵)，$U_R^{-1} M U_R=o(1)$，其右上块为
$$
                 -4\pi a\,P_{\rm m}\mathcal C(v_*)|_{\rm x}+o(a).
$$
两侧各在图内再正交归一的矩阵趋于单位，故去掉这一步内块归一不改交叉块首项。指数的二次以上右上块均至少含一次这个块，总和 $o_n(a)$。由 (3) 得
$$
      \boxed{\qquad
        m_S=m_R+2\pi n\ell\,a^2 C_{\rm m}
                             +o_n(a^2+|m_R|).
          \qquad}                                                  \tag{4}
$$
系数是 $+4\pi$ 的换算漏入和 $-2\pi$ 的有序对容斥之和。这里先不估计 $M_{{\rm m}{\rm m}}m_R$ 相对于二阶的大小，只将它纳入 $o_n(|m_R|)$。

## 用零步确定图内高度

由 [C129 (1)](weight.md#结论) 和 [C130 (1)](end.md)，未被消去的量是
$$
             L_{3,S}z_3(S)+a^2 C'+o_n(a^2)
$$
其中 $C'$ 按诸构形取列，独立于 $n$。由 [C125 (1)–(2)、(5)](potential.md#结论)，有
$$
                    L_{3,S} I_S\to B\mathcal J,\qquad
                        a^{-1}L_{3,S}J_S\to L_{\rm x},             \tag{5}
$$
$L_{\rm x}$ 在所有固定 $n$ 相同。说明这些积分的截断。各端用同一光滑孔 $\chi$ 且相对半径 $R_-/S\asymp d^\lambda$，二点参考两端完全相同。按 C125 逐端将同一位移的单位距参考奇性减去，皆有可积上盖。外侧 $\psi$ 的相对半径 $R_+/S\asymp d^{-\lambda}$，应用其无穷远上盖即可。C125 所用的幂可比本文的 $\lambda$ 稍大，留出固定倍数余量。居中造成的 $P W_3$ 误差在整个体积可取任意预定高幂。严格分离位置取极限以后，磁列的读数即单位距二点定标的体积插入，由[基点一次项](../calibration/whitney.md#基点的一次项) 等于 $B\mathcal J$。非磁列的极限用 Ga20 的正交代表。此处需要的是这些读数的值，只用固定步增量不够。

于是存在不依 $n$ 的列 $C''$，满足
$$
       D^{\rm obs}_{k+n}\equiv B\mathcal J m_R+
                  2\pi n\ell\,a^2 B\mathcal J C_{\rm m}
                    +a^2 C''+o_n(a^2+|m_R|).
                                                                    \tag{6}
$$
在 $n=0$ 施同一 $\Pi(E)$。按 [Ca6 (2)](../calibration/chart.md#对任意主尺度的匹配)，左侧为 $O(d^{\rho+1})$。右侧因 $\Pi(1)=1$，第一项不变，线性项贡献至多 $C a^2$，末项仍为 $o(a^2+|m_R|)$。由 $B\mathcal J$ 可逆即得
$$
                              |m_R|\le C a^2 .
$$
这一步允许测量差初值包含一个有限二次常数，无需预先计算它。再把 (6) 施 $\Pi$ 后的 $n$ 与零相减，常数项消失，线性项保留原斜率，剩余为 $o_n(a^2)$，即得 (2)。最后取 $n=1$，与 [Ca7 (2)](../calibration/common.md#固定坐标) 比较。先吸收 $o(|f(x^\sharp_i)|)$ 得 $|f(x^\sharp_i)|=O(w_i+a^2)$，再除 $\ell$ 并作 $\mathcal J^{-1}$，证明 (1)。
