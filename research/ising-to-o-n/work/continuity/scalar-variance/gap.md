# 象限角边缘的 Poincaré 不等式

取任意非空有限图上的铁磁 XY 模型，权为
$$
 \exp\left(\sum_{i<j}J_{ij}s_i\cdot s_j+
       \sum_i (\ell_i s_i^1+r_i s_i^2)\right),\qquad
       J_{ij}\ge0,\quad \ell_i,r_i>0 .
$$
外场方向可以随点改变。置
$$
 s_i=(a_i\sigma_i,b_i\tau_i),\quad
       a_i=\cos t_i,\quad b_i=\sin t_i,\quad 0\le t_i\le\pi/2,
       \qquad d_i=\min(\ell_i,r_i).
$$
$\sigma_i,\tau_i$ 取符号。记全部 $t_i$ 的边缘为 $\mu$。

**定理。** 对任意实 $C^1$ 函数 $F$，
$$
      \boxed{\quad
        \operatorname{Var}_{\mu} F
          \le \sum_i \frac1{d_i}\,\mu\big[(\partial_i F)^2\big] .
       \quad}                                                       \tag{1}
$$
特别地，所有场沿同一向量、模长为 $h_i>0$ 时，在与场成 $45^\circ$ 的正交坐标下，右端的权为 $\sqrt 2/h_i$。常数不依赖边、度数、图大小或磁化相。该结论只涉及象限角，未对任意依赖符号的 $F$ 给出同一个界。

## 保序与角变分

先验下 $t_i$ 独立均匀，符号均为独立公平号。给定 $t$，两套符号是独立 Ising 系统。第一套的耦合与场为 $J_{ij}a_i a_j,\ell_i a_i$，第二套为 $J_{ij}b_i b_j,r_i b_i$。记各自的单点均值为 $M_i,N_i$。

有限图上非负场 Ising 的符号单项式均值及两单项式协方差均非负。单份按指数幂展开证明前者。后者用独立副本 $\sigma'$，置 $p_i=(\sigma_i+\sigma'_i)/2$，$q_i=(\sigma_i-\sigma'_i)/2$。各点先验下 $(p_i,q_i)$ 等概率为两根轴的正负单位向量，故所有单项式期望非负。双份指数为 $p_i p_j,q_i q_j,p_i$ 的非负组合，任意符号单项式的两份之差也是 $p,q$ 单项式的非负组合。乘两个这样的差再积分得到两倍协方差。故对场、耦合求导也有相应的单调性。

设 $\mu$ 的 Lebesgue 密度正比于 $e^W$，其中 $W=\log Z_1(t)+\log Z_2(t)$，$Z_1,Z_2$ 为两套符号配分。该密度严格正，且可沿立方体的每个面作光滑偶延拓。确实，把某个 $a_i$ 或 $b_i$ 单独变号可由相应符号变号抵消。对 $i\ne j$ 有
$$
          \partial_i\partial_j W\ge0,\qquad
          \partial_j M_i\le0,\quad\partial_j N_i\ge0 .             \tag{2}
$$
后两个不等式也允许 $i=j$。第一式只需对每套符号用链式法则。对数配分关于耦合与场的一阶、二阶偏导均非负。在同一套中各参数的一阶导同号，异点混合二阶导也非负。

设
$$
       v_i=M_iN_i,\qquad
       T=\sum_j(\ell_j b_j N_j-r_j a_j M_j).
$$
由 (2) 得
$$
   \partial_i T\ \ge\ \ell_i a_i N_i+r_i b_i M_i
       \ \ge\ d_i(a_i+b_i) v_i\ \ge\ d_i v_i.                       \tag{3}
$$
在立方体内部 $v_i>0$，因为两套单点场皆严格正，单点均值至少是对应裸场的双曲正切。

对全体自旋作同一无穷小正转动。每条边能量不变，外场指数的导数为 $\sum_j (r_j s_j^1-\ell_j s_j^2)$。象限角 $t_i$ 的导数几乎处处为 $\sigma_i\tau_i$。单点折叠映射连续且分段等距，故对 $C^1$ 函数可在积分下求导。按符号平均得到
$$
              \mu(FT)=\sum_i \mu(v_i\,\partial_i F).                 \tag{4}
$$
特别地 $\mu T=0$。

## 递增的首个非平凡特征函数

给定任意正常数 $c_i$，考虑 Neumann 算子
$$
              L=-\sum_i c_i(\partial_i^2+(\partial_i W)\partial_i).
$$
下面给出所需的谱论步骤。只用 $W$ 的光滑偶延拓及 (2) 的第一式。

把立方体各向偶延拓成周期 $\pi$ 的环面，取各坐标分别为偶函数的闭子空间。对 $\delta>0$，以极小化
$$
       \|U-G\|_{L^2(\mu)}^2+\delta\sum_i c_i\|\partial_i U\|_{L^2(\mu)}^2
$$
定义 $U=R_\delta G$。在带相应加权一阶范数的 Hilbert 空间上，由配方或正交投影可知极小者存在唯一。变分方程是 $(1+\delta L)U=G$。$R_\delta$ 在 $L^2(\mu)$ 上为正、自伴、单射，映射有界集到一阶范数有界集。后者在 $L^2$ 中相对紧，因为 $e^W$ 有正上下界，普通 Fourier 系数在频率 $>K$ 处的平方和由一阶范数平方乘 $C/K^2$ 控制。故 $R_\delta$ 紧。常数是本征值一的全部本征函数。其余本征值为 $(1+\delta\lambda)^{-1}$，其中 $\lambda>0$。记最小的正 $\lambda$ 为 $\lambda_1$。对应特征函数及光滑偶右端的解均光滑。事实上把一阶项移到右端，常系数算子 $1-\delta\sum_i c_i\partial_i^2$ 的 Fourier 逆增益两阶，从一阶范数起逐次提升即可。

取 $\delta$ 充分小，使
$$
                    \delta\max_i\sum_j c_j\|\partial_{ij}W\|_\infty<1 .
$$
若光滑偶函数 $G$ 在原立方体上逐坐标递增，$U=R_\delta G$ 也递增。写 $U_i=\partial_i U$，微分得
$$
      (1+\delta L)U_i-\delta\sum_j c_j(\partial_{ij}W)U_j
                              =\partial_i G\ge0.
$$
若所有 $U_i$ 的共同最小值为负，取达到此值的 $i$ 和位置。该点不在第 $i$ 坐标的两面，因为那里的 $U_i=0$。在其它坐标面上 $U_i$ 有偶延拓，故仍是局部极小，$LU_i\le0$。用 (2) 对 $j\ne i$ 的项代入 $U_j\ge U_i$，得左边至多
$$
        \left(1-\delta\sum_j c_j\partial_{ij} W\right)U_i<0 ,
$$
矛盾。

光滑偶递增函数张成的空间在 $L^2(\mu)$ 中稠密，因为它包含 $\sin^2 t_i$ 的所有单项式，而 $t\mapsto(\sin^2 t_i)_i$ 是到单位立方体的同胚。选一个这样的函数 $G$，使其在 $\lambda_1$ 特征空间的投影不为零。由紧自伴算子的正交展开，
$$
      (1+\delta\lambda_1)^n R_\delta^n(G-\mu G)
                   \longrightarrow U\quad\text{于 }L^2(\mu),
$$
其中 $U$ 是该非零投影。左边均递增，故 $U$ 各分布偏导非负，由光滑性即为逐点递增。于是 $\lambda_1$ 确有非恒定递增特征函数。

## 谱隙

在上节取 $c_i=1/d_i$，并取递增的首个非平凡特征函数 $U$。因 $U$ 非恒定且 $v_i$ 在内部严格正，(4) 给 $\mu(UT)>0$。用 (3) 和 (4) 得
$$
  \lambda_1\mu(UT)=\mu((LU)T)
       =\sum_i d_i^{-1}\mu(\partial_i U\,\partial_i T)
       \ge\sum_i\mu(v_i\partial_i U)=\mu(UT).
$$
故 $\lambda_1\ge1$。变分表述立即给 (1)，对一般 $C^1$ 函数可作偶延拓并在一阶范数下逼近。

## 给定其它分量

对任意 $N\ge2$ 的同类球面模型，取两个坐标轴。第 $i$ 点在这两轴上的外场分量为 $\ell_i,r_i>0$，允许还存在其它方向上的任意场。给定全体其它分量，记在这两轴上的半径为 $\rho_i$。几乎处处 $\rho_i>0$。先验下剩余角独立均匀，所以此时边参数变为 $J_{ij}\rho_i\rho_j$，两场变成 $\ell_i\rho_i,r_i\rho_i$。对只通过其它分量及所选两轴的象限角取值的 $F$，(1) 直接给
$$
 \operatorname{Var}(F\mid\text{其它分量})
     \le \sum_i\frac{1}{d_i\rho_i}
                   \mathbb E[(\partial_{t_i}F)^2\mid\text{其它分量}].
$$
若 $F$ 在球面上光滑，由于角向切向量长为 $\rho_i$，右侧至多
$\sum_i d_i^{-1}\mathbb E[|\nabla_{s_i}F|^2\mid\text{其它分量}]$。
