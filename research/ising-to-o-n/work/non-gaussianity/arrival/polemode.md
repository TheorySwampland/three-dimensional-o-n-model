# 正秩一增边后一个高斯向量的二次型

**研究推导，待复核。** 固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)取三维最近邻模型的热力学极限，假设 W 和[可积二荷纪录](../polar/moment.md#极限的乘积)。在这些假设下，必有一列**有限图**零场铁磁 $O(N)$ 模型和逐点非负的实权 $F_i,H_i$，满足
$$
 \begin{gathered}
 M=\sum_i F_i s_i\ \Longrightarrow\ Z\sim\mathcal N(0,I_N),\\
 \left\|\sum_i H_i\,s_i^{\mathsf T}T s_i
                                -M^{\mathsf T}T M\right\|_p\to0
          \qquad(T=T^{\mathsf T},\ \operatorname{tr}T=0).
 \end{gathered}                                                       \tag{1}
$$
第一行也有所有固定次矩收敛，第二行可取任意固定 $1\le p<\infty$。两权的支撑可相隔任意多格，且各点系数最大值都趋于零。图只多加一份完全图的秩一正耦合。这里没有假定磁核是牛顿核、$K_0=0$ 或 $b_R/g_R$ 有正下界。

令 $z_i=s_i^1+\mathrm i s_i^2,\ m=\sum F_i z_i,\ Q=\sum H_i z_i^2$。则
$$
           \frac{\langle \bar Q m^2\rangle^2}
                {\langle |m|^2\rangle^2 \langle |Q|^2\rangle}
                    \longrightarrow 2 .                             \tag{2}
$$
确实 $Q-m^2$ 在二阶均方趋零，极限复高斯的二阶、四阶模矩分别为二和八。因此即使只对有上述增边的图，证明 (2) 左侧不大于 $2-c_N$，其中 $c_N>0$，也能排除该纪录上的 W。这里的目标严格弱于[树上秩一比较 (6)](tree.md#任意有限分量)。注意这项检验使用正增边，不能把增边后的图再次视为原来的最近邻模型。

## 固定增边参数

沿[磁链](../tensor/apply.md#结论)和[独立剩余张量](../frequency/residual.md#等式)的共同子列，取非负非零光滑紧支窗 $f,h$，令 $(f,f)_G=1$。记
$$
         p_f=G*f,\qquad c_h=\frac{\alpha}{2}\int h p_f^2>0 .
$$
正性由 $\alpha>0$ 和正 Yukawa 混合给出，故两窗可分离。格点的 $X_R(f)$ 用 $\sqrt2/(R^3\sqrt{g_R})$ 为系数，再除以单轴标准差使各轴方差精确为一，标准差趋于一。写作 $X_R(f)=\sum_i l_i s_i$。对 $0<\tau<1$，乘权
$$
                         e^{\tau |X_R(f)|^2/2}
$$
并归一。对 $i<j$ 是增添耦合 $\tau l_i l_j\ge0$，同点项是常数。

这份倾斜可以把原格点联合分布和任意固定次矩传到极限。事实上由[单侧源高斯界 (2)](../../phase-diagram/charge.md)和共同旋转，
$$
       \langle e^{u\cdot X_R(f)}\rangle\le e^{|u|^2/2}.
$$
对独立标准正态 $u$ 以 $\sqrt{\tau'}u$ 代入再积分，得
$$
           \left\langle e^{\tau'|X_R(f)|^2/2}\right\rangle
                                  \le(1-\tau')^{-N/2}
                  \qquad (\tau<\tau'<1).
$$
结合原格点张量的[固定高矩界](../polar/moment.md#极限的乘积)，由 Hölder 即有一致可积性。可以先做热力学极限再取格距极限，也可对每个 $R$ 选充分大的有限偶周期体积。这里不需格点张量的实指数矩一致。

## 逼近磁极点

极限场分解为
$$
       X=p_f Z_0+X^\perp,\qquad Z_0=X(f),
$$
其中 $Z_0$ 标准正态，$X^\perp$ 与 $Z_0$ 独立。[剩余张量](../frequency/residual.md#等式) $E_T(h)$ 与整个 $X$ 独立。故倾斜后，在一份概率空间上只须以 $(1-\tau)^{-1/2} Z$ 代替 $Z_0$。令 $\delta=1-\tau$，代入张量分解得
$$
 \begin{aligned}
    \delta D_T(h)
      ={}&c_h Z^{\mathsf T} T Z
             +\sqrt\delta\,\alpha\int h p_f\, Z^{\mathsf T}T X^\perp\\
         &+\delta\,\frac\alpha2\int h\,{: (X^\perp)^{\mathsf T}T X^\perp :}
             +\delta E_T(h) .
 \end{aligned}
$$
因 $T$ 无迹，换一个各轴相同的方差作 Wick 扣除不改变读数。除首项外各项的任意固定次范数都趋零。于是取
$$
          F_i=\sqrt\delta\,l_i,\qquad
          H_i=\frac{\delta\,h(i/R)}{c_h R^3 b_R}
$$
并按先取体积与 $R$、再取 $\delta\downarrow0$ 的顺序，选对角列就得 (1)。最大系数结论用 $R^3b_R\to\infty$ 和 $R^3\sqrt{g_R}\to\infty$，分别由可积纪录和[普通增长](../twoplane/regular.md#结论)给出。

同一增边还允许同时使用任意有限组非负磁窗 $f'$ 和张量窗 $h'$。只需把新增磁窗的 $\sqrt\delta X_R(f')$ 再除以 $(f',f)_G$，张量窗用各自的 $c_{h'}$。高斯分解时磁窗的主项皆为同一 $Z$，其余项有 $\sqrt\delta$ 因子。因此对任意预选的有限个分离小盒，都能用各盒内独立选定的窗同时产生 (1) 的同一向量和各个二次型。

## 条件符号的后果

以下在这列增边后的有限图上工作。先给定各点各轴绝对值 $a_i^b=|s_i^b|$。各轴的条件符号图相互独立，每一轴是边强 $J'_{ij}a_i^b a_j^b$ 的零场 Ising，$J'$ 表实际增边后耦合。由 (1) 读 $T=e_b e_b^{\mathsf T}-e_c e_c^{\mathsf T}$，条件独立给
$$
                  \mathbb E\operatorname{Var}(M_b^2\mid a)\to0 .
                                                                     \tag{3}
$$
事实上对应误差的条件方差正好是两轴磁平方的条件方差之和。再各自作 Edwards–Sokal 展开。即将每边权写成常数乘
$1+[\exp(2J'_{ij}a_i^b a_j^b)-1]\mathbf1_{\sigma_i^b=\sigma_j^b}$，展开后给定边集，每个连通簇给一个独立公正符号。

在第 $b$ 轴令
$$
        w_C^b=\sum_{i\in C} F_i a_i^b,\qquad
        C_b=\arg\max_C w_C^b,\qquad W_b=w_{C_b}^b,
$$
平手时按预先给定顺序取一个簇。给定幅度及各边集，记条件资料为 $\mathcal E$，则
$$
    \operatorname{Var}(M_b^2\mid\mathcal E)
                   =2\sum_{C\ne D}(w_C^b w_D^b)^2
                   \ge2\left(\sum_{C\ne C_b}(w_C^b)^2\right)^2.
$$
结合 (3)，除一个最大簇以外，磁权的平方和在二阶均方趋零。故 $M_b-W_b\sigma_{C_b}$ 在二阶均方趋零。$(W_b)_b$ 共同收敛到 $(|Z_b|)_b$；固定高矩由 $\sum_C(w_C^b)^2=\mathbb E[M_b^2\mid\mathcal E]$ 控制。

对 $b\ne c$，取 $T=e_b e_c^{\mathsf T}+e_c e_b^{\mathsf T}$。按簇符号的正交性，(1) 给出
$$
        \boxed{\quad
        \mathbb E\sum_{C,D}
            \left(\sum_{i\in C\cap D} H_i a_i^b a_i^c
                               - w_C^b w_D^c\right)^2\to0 .
                \quad}                                              \tag{4}
$$
因此两色最大簇在任意预选张量窗内的交集权与 $W_bW_c$ 相差趋零，其他簇对的交集权平方和趋零。特别地这些最大簇以趋于一的概率在每个预选小盒内相交。用多枚磁窗时，两个磁读数之差在二阶均方趋零，故同色的簇权向量之差的平均平方和趋零。由最大簇极限权几乎处处严格正，有限多窗还可用同一个最大簇。以上均为秩一增边后的必要条件，没有直接断言原格点的零场条件簇也满足它们。
