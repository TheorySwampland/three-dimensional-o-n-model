# 用两种无迹矩阵读两条接入桥的占用乘积

**研究推导，待复核。** 沿用[磁振幅相同而二荷振幅可变](../arrival/ratio.md)的三维最近邻、任意固定有限 $N\ge3$、偶周期磁化率端点 $\beta_*$ 以及 W。先送热力学极限。$r\ll s$ 是两个可积二荷牛顿纪录，$s g_s/(r g_r)\to1$，沿子列取
$$
       c_l=b_l/(\sqrt2\,g_l),\qquad c_s/c_r\longrightarrow\lambda\in[0,1].
$$
$p=[p_0]_r$ 为普通磁窗，$p_0\ge0$ 光滑紧支，$[p_0]_r(i)=p_0(i/r)/(r^3\sqrt{g_r})$。$W$ 是外尺度 $s$ 的一枚光滑非负环带窗，按 $V(0,W)/\sqrt{g_r}\to1$ 计费。实轴 $X,Y,Z$ 含 $\sqrt2$，$G(x)=1/|x|$，$\alpha=1/\sqrt2$，$P=G*p_0$。

## 结论

读两条从 $p$ 出发、分别到 $W$ 的真实普通桥，指定配对测度 $\pi=\Pi_{pW,pW}$，只除一次配分。两条实际占用分别记 $L_1,L_2$，位置除以 $r$，真实停留除以 $r^3 b_r$。对任意实光滑紧支窗 $u,v$，
$$
        \boxed{\qquad
          \int L_1(u)L_2(v)\,d\pi\ \longrightarrow\
                 \lambda\alpha^2\int u(x)P(x)\,dx\int v(y)P(y)\,dy .
               \qquad}                                              \tag{1}
$$
总质量趋于 $\lambda(\int p_0)^2$，每份紧支占用有全部固定阶上界，见[外臂接入](../arrival/orthogonal.md#结论)及[接入两桥的矩](../arrival/mixed.md#接入两桥)。本页没有假设末图无迹张量在这两条桥以后仍由末图磁场决定。

## 两种同方差的矩阵

固定 $u=v$，写 $L_i=L_i(u)$。对实对称无迹矩阵 $S$ 记
$$
    D_S=\frac1{2r^3b_r}\sum_j u(j/r)\,\mathbf S_j^{\mathsf T} S\mathbf S_j,
       \qquad  F_S=\langle X_W Y_W X_p Y_p D_S^2\rangle .
$$
令 $A=E_{11}-E_{22}$，$B=E_{12}+E_{21}$。令 $\Gamma=\Pi_{WW,pp}$ 是另两条指定桥，$L_W,L_p$ 读相应的 $u$ 占用。则在格点有恒等式
$$
         \boxed{\qquad F_B-F_A=
                    4\int L_1 L_2\,d\pi+2\int L_W L_p\,d\Gamma .
                       \qquad}                                      \tag{2}
$$
按[真实矩阵切口](../tensor/cut.md)计算。若标记都不在这两条路径上，直接读共同余图的 $\langle (D_S^q)^2\rangle_q$，两种矩阵正交共轭所以精确相等。只有一枚标记留余图时条件均值为零。

* 用 $A$ 时两条线都只能同色相接，贡献 $(L_1-L_2)^2$。
* 用 $B$ 时，两次换色在同一条线上，贡献 $L_1^2+L_2^2$。在不同线上各换色一次，可以是两条交叉的接入线，贡献 $2L_1L_2$；也可以是外端互接、内端互接，贡献 $2L_W L_p$。实际停留内的有序插入同样按单纯形体积计，故没有遗漏同址项。

两式相减即得 (2)。

## 外端互接

在 $\Gamma$ 上先读 $WW$ 路，再在其余图开 $pp$。由一次矩阵切口，
$$
          \int L_W L_p\,d\Gamma
            =\int L_W\,\langle X_p^2 D_A^q\rangle_q\,d\mu_{WW}.
$$
由[双远端切口](../arrival/switch.md#结论)连同[二荷振幅比的推广](../arrival/orthogonal.md#结论)，有紧支时间权时，内磁场及其真实张量随切口收敛到独立的磁高斯场和无迹 Wick 平方，带固定矩也成立。故
$$
         \int L_W L_p\,d\Gamma\ \longrightarrow\
              \lambda\alpha^2\int u(x)\,dx \int u(y)P(y)^2\,dy .    \tag{3}
$$
若 $u$ 有号，先按正包络及线性组合读两枚测试。即使 $\Gamma$ 总质量无界，(3) 仍只读有一枚紧支时间的直接外桥。

## 两种物理矩的极限

在含 $u,p_0$ 支撑的足够大实心盒中，用[无迹外端预测 (3)](../arrival/square.md#结论)及其[振幅比版本](../arrival/ratio.md#结论)。取外端矩阵 $(E_{12}+E_{21})/2$，给内磁窗 $X_p,Y_p$ 和 $D_S$ 加纯虚参数。极限中外端读数是 $\lambda m_1m_2$，其中 $m_i$ 是容量势的第 $i$ 轴高斯预测，在盒内与同轴的普通磁腿协方差为一。$D_S$ 换成
$$
              Q_S=\frac\alpha2{:}\mathbf X^{\mathsf T}S\mathbf X{:}(u).
$$
可以对特征函数求这里需要的四次导数。说明这一点以避免用到 $X_W Y_W$ 未经条件平均的总变差。照[有限阶差商](../arrival/mixed.md#将有界读数微分回有限阶)，在固定有限图把两根外腿先配出。直接互接时沿线读矩阵 $\exp(\mathrm i t L_W S)$ 的 $12$ 元，无标记时为零，模至多 $C|t| L_W(|u|)$。两条接入线时，各自读相同矩阵的相应元，并在每条线上留一枚磁源腿，求和使用同一非负内窗 $p$。其余测试取末图的联合特征函数。对纯虚指数参数逐次微分，直接项总含至少一份紧支时间，若使用正包络，可另付固定次时间矩。故所有固定阶导数在原点附近一致有界，由[直接桥标记矩](../arrival/remote.md#标记及末图的矩)和接入桥高矩即可。所用末图的 $B$ 型标记可由 $A$ 型作颜色旋转。于是用有限差商再取导，得到
$$
            F_S\ \longrightarrow\
                    \lambda\,\mathbb E[m_1m_2 X(p_0)Y(p_0) Q_S^2].
$$

右边的 Wick 计算与 (2) 的切口相同。两份标记成圈时，两种矩阵都付相同的 $\operatorname{tr}S^2$。两次插入在同一条开放线上时，$A^2=B^2$，也抵消。两根接入线各作一次插入时，$B$ 读跨色，$A$ 读同色且系数为负，两者之差为 $4\alpha^2(\int u P)^2$。外端互接、内端互接时，只有 $B$ 有贡献，为 $2\alpha^2(\int u)(\int uP^2)$。因而
$$
      \lim(F_B-F_A)=
          4\lambda\alpha^2\left(\int uP\right)^2+
          2\lambda\alpha^2\int u\int uP^2 .
$$
由 (2)、(3) 得 (1) 的同窗情形。两条接入桥对称，极化即得全部式子。
