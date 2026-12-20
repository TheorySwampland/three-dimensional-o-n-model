# 沿树路径压缩支枝与相邻两源

取整数 $N=2\alpha\ge2$，有限树上的中心高斯场 $X_i\in\mathbb R^N$，各列独立，单列精度矩阵正定，非对角元在树边上为负，其余为零。各点可有任意非负整数次的 $|X_i|^2/2$ 标记。以标记乘积重权后的归一化期望记作 $\mathbb E_S$。记 $A$ 为**未重权**高斯在各标记行的协方差，重标记分成相同的行。给两指定点 $p,q$，在标记行上取列
$$
        U=\operatorname{Cov}(X_S^1,X_p^1),\qquad
        V=\operatorname{Cov}(X_S^1,X_q^1).
$$
协方差同样未重权。用[积和式矩阵](../infrared/mixed-leaf.md)的混合二次型
$$
       Q_A(U,V)=\frac{MUV^{\mathsf T}M+MVU^{\mathsf T}M}{2\alpha}
                 -\partial_{(UV^{\mathsf T}+VU^{\mathsf T})/2}M,
       \qquad M=\nabla\log\operatorname{per}_\alpha A .
$$
极限中有重复标记行时，积和式非零，因此整个定义按矩阵元连续。本文有以下结论。

* $p,q$ 不同。为证明 $Q_A(U,V)\succeq0$，可以将离开 $p,q$ 间唯一路径的每棵支枝替换成该路径点上的若干独立叶子，方差由支枝自身的径向多项式根给出。这个比较在二次型层面成立。
* 当 $N\ge3$ 且 $p,q$ 相邻时，$Q_A(U,V)\succeq0$。先给未重权高斯的单分量相关系数 $\rho$ 满足下式时的短证明，
$$
            \boxed{\qquad
             \rho^{-2}-1\le\frac{4\alpha(\alpha-1)}{\alpha+1},
             \qquad}                                                  \tag{1}
$$
再由[加权星叶比较](../infrared/weighted-leaf.md)去掉 (1) 的限制。这里不对其余边强、标记点位置、标记重数作限制。更一般地，可把相邻换成从 $p$ 到 $q$ 的开路径上没有标记且从这些中间点分出的支枝上也都没有标记。
* 当 $p=q$ 时对全部 $N\ge2$ 无条件成立。

如[有符号方向公式](leaf.md#对两键下界的含义)，半正定结论给出，对树上任意实列 $w$，有
$$
      \operatorname{Cov}_S(X_p\cdot X_q,|X_w|^2)
       \le\frac2N\mathbb E_S(X_p\cdot X_w)\,\mathbb E_S(X_q\cdot X_w).
                                                                        \tag{2}
$$
未标记行也允许出现在 $w$ 中，代入二次型的测试列为其未重权协方差在各标记行上的限制。

## 共同平移下的压缩

先取一组独立于其余变量的中心高斯残差 $\xi_i$，单分量协方差 $B$，各标记行为 $Y+\xi_i$，$Y$ 是同一随机向量。给定 $Y=y$，$z=|y|^2/2$，标记的条件积分为
$$
          F(z)=\mathbb E\prod_i\frac{|y+\xi_i|^2}{2}
                          =\prod_l(z+r_l).
$$
暂设所有 $r_l$ 互异且严格正。取实测试列 $W$，按[公共高斯流](flow.md#记号及条件)定义 $b_l[W],E_l[W]$，均只用 $B$。把整组换成 $Y+\xi_l'$，其中各 $\xi_l'$ 独立，方差 $r_l/\alpha$，将测试列换成 $W'_l=b_l[W]$。则条件积分不变，沿相应测试列的平移梯度也不变。对协方差沿 $W W^{\mathsf T}$ 的对数导数，原值减去新值恰好是
$$
                        \sum_l\frac{E_l[W]}{z+r_l}.                   \tag{3}
$$
这正是[谱分式 (2)](../infrared/spectral-residue.md#一阶极点)。

可同时对许多条件独立的组实施这一步。对总标记积分沿所有行的合并测试列作协方差导数时，组间项仅为相应平移梯度的内积，所以在压缩前后相同。给定全部组的公共向量后，变化仍只是逐组相加的 (3)。因此对未加条件的 $M$，有
$$
       M[W]-M'[W']=\sum_g\sum_l E_{gl}[W_g]\,
                        \mathbb E_S\frac1{z_g+r_{gl}},                 \tag{4}
$$
其中每组可有自己的公共向量 $Y_g$，$z_g=|Y_g|^2/2$。共同向量的边缘律在两边一样。

## 改变公共向量的协方差

若 $U,V$ 各自在每个组内为常数，则压缩后的方向 $U',V'$ 仍取各自的该常数，因为 $b_l[\mathbf1]=1$。由 $E_l\mathbf1=0$，极化 (4) 知
$U^{\mathsf T}MW=(U')^{\mathsf T}M'W'$，对 $V$ 亦同。因此计算 $Q_A(U,V)[W]$ 时，梯度乘积项压缩前后相同。若仅改变各组的公共向量的协方差，使整个标记行协方差的导数为 $(UV^{\mathsf T}+VU^{\mathsf T})/2$，则
$$
  Q_A(U,V)[W]-Q_{A'}(U',V')[W']
      =\sum_{g,l} c_{gl} E_{gl}[W_g],\qquad
    c_{gl}=-\frac d{dt}\mathbb E_{S,t}\frac1{z_g+r_{gl}}\bigg|_{t=0}.
                                                                         \tag{5}
$$
这里 $A'$ 表示压缩后的协方差，$\mathbb E_{S,t}$ 使用改变后的公共向量及原来的条件积分重权。每组内部残差及相应的根不随 $t$ 改变。若对每个 $g$，$c_{gl}$ 随 $r_{gl}$ 递减且非负，而各组都有[前缀半正定](flow.md#记号及条件)，则 (5) 非负。

## 树的归一化

从 $p$ 取根，先把 $X_p$ 改成方差一。依次把其余点乘以正常数，使未重权时每个子点给定父点的条件均值等于父点。事实上从树的叶子逐个配方积分，每步只改变父点的对角精度，故未归一化条件均值为父点的正倍数。这样整棵树从根开始逐边加独立的各向同性高斯增量。所有按点调整都是正对角合同，标记只多出常数，$Q$ 的半正定结论在同时变换测试列后不变。

当 $p=q$ 时，标记上的协方差是[层次协方差 (6)](flow.md#直和与树)，$U=V=\mathbf1$，直接用该文的有符号上界。允许把内部点上的标记变成零方差叶点，再以正方差趋零处理。

当 $p\ne q$，令 $Y_g$ 为 $p$ 到 $q$ 的路径上各个点的向量。对路径上的每一个点，将从它离开主路径的所有支枝及它本身的标记归作一组。给定 $Y_g$ 后，组内残差构成独立增量树，因而有前缀半正定。无标记时相应组直接略去。$U,V$ 在各组上为常数。对路径公共变量施行指数倾斜
$$
                            \exp(tY_p\cdot Y_q/2).
$$
这将未重权精度降低 $t(e_p e_q^{\mathsf T}+e_q e_p^{\mathsf T})/2$，故未重权协方差导数恰为 (5) 所需。于是
$$
       c_{gl}=-\tfrac12\operatorname{Cov}_S
                     \big((z_g+r_{gl})^{-1},\,Y_p\cdot Y_q\big).
                                                                         \tag{6}
$$

给定 $Y_g$ 后两端条件独立。每端条件均值都沿 $Y_g$，且模为 $|Y_g|$ 的非负不减函数。这可沿路径由端点逐次验证。相邻两点的条件转移在给定前一点 $R e$ 后，下一点 $r\omega$ 的权为某个正径向测度乘
$\exp(J R r\, e\cdot\omega)$，$J>0$。径向测度吸收了另一侧全部分支及余下的路径积分。记
$$
 B_N(s)=\int e^{s e\cdot\omega}\,d\omega,\qquad m_N=(\log B_N)' .
$$
$m_N(0)=0$ 且 $m_N'$ 是方差，故 $m_N$ 在正半轴非负不减。当 $R$ 增大，径向律按单调似然比递增，因为
$\partial_R\log B_N(J R r)=Jr m_N(J R r)$ 随 $r$ 递增。若后续条件均值为 $\omega f(r)$，$f$ 非负不减，则当前模为该径向律下 $f(r)m_N(J R r)$ 的期望，仍非负不减。以端点的 $f(r)=r$ 起步即可。这也包括 $g$ 为端点的情形。

因此 $Y_p\cdot Y_q$ 给定 $Y_g$ 的条件均值是 $z_g$ 的不减函数。(6) 非负，且随 $r_{gl}$ 增加而递减，因为 $1/(z+a)-1/(z+b)$ 在 $0<a<b$ 时不增。由 (5) 得到沿路径的比较。逼近零方差及重根时，在各个组内取带正叶方差的树形单根逼近。各根连续收敛，$W'$ 也可以取子列收敛，因为 $b_l$ 是概率权的平均，见[一阶极点](../infrared/spectral-residue.md#一阶极点)。所以为得到半正定性，只须对压缩后的独立叶情形处理任意测试列。对落在主路径点上的原标记，可以直接保留，不作组内压缩。

## 只保留根点的一次压缩

以下补充另一种用法。取任意分组，令
$$
      A=\operatorname{diag}(B_g)+\mathbf1\mathbf1^{\mathsf T},
     \qquad U=\mathbf1,\quad V|_g=v_g\,\mathbf1_g,\quad v_g\ge0 .
$$
只要求 $B_g$ 具有前缀半正定，不必来自树。令公共标准高斯向量为 $G$。用
$Y_g(t)=(1+t v_g/2)G$ 做 (5) 的变化即可。记
$$
 d\mu(z)\propto z^{\alpha-1}e^{-z}\prod_{g,l}(z+r_{gl})\,dz,\qquad
 \ell_{gl}=(z+r_{gl})^{-1},\qquad p_{gl}=z\ell_{gl}.
$$
这是给 $z=|G|^2/2$ 的重权径向分布。直接求导得
$$
 c_{gl}=v_g\mu(z\ell_{gl}^2)
      -\operatorname{Cov}_\mu\left(\ell_{gl},\sum_{b,j}v_b p_{bj}\right).
                                                                         \tag{7}
$$
两项都非负且在每一组内随根参数递减。故
$$
           Q_A(U,V)[W]\ge Q_{\mathbf1\mathbf1^{\mathsf T}
                 +\operatorname{diag}(r_{gl}/\alpha)}(U',V')[W'] .    \tag{8}
$$
此处 $(U',V')$ 在每个子块上仍是 $(1,v_g)$。新星图的第二个源未必是该协方差下的超调和列，因此还不能直接用星图的两正源定理。

## 相邻两源

设 $N\ge3$。在根点 $p$ 归一化后，令 $C$ 为 $q$ 以下的全部标记，含 $q$ 自身的标记，$\delta$ 为从 $p$ 到 $q$ 的增量方差。两个源在标记集上的方向恰为
$$
              U=\mathbf1,\qquad V=\mathbf1+\delta\mathbf1_C,
                       \qquad \delta=\rho^{-2}-1.
$$
若中间有若干无标记、也无带标记分支的点，先将各个独立增量合并即可。将 $C$ 整体视为一组，在根点执行 (8)。其他各组可为根点的其余分支。记压缩后的星图协方差为 $A_*$，叶参数改用单下标 $r_i$，置 $Q_0=Q_{A_*}(\mathbf1,\mathbf1)$，$m_*=\mu(z)$。此处 $Q_0\succeq0$ 见[星图公共方向](../infrared/star-positive.md)。

先给出不依赖后面加强式的 (1) 证明。置 $\sigma_i=r_i/\alpha$，$R_i=\mu(p_i)$，$r_i'$ 表示 $(M_* W')_i$，$q_i=(Q_0W')_i$。由[不同叶权的公式 (3)–(4)](../infrared/mixed-leaf.md#公共方向的余量)，
$$
  Q_{A_*}(\mathbf1,e_i)[W']
       \ge \frac{(m_*+\sigma_i R_i)(r_i')^2-q_i r_i'}{\alpha-R_i}
       \ge -\frac{(1+1/\alpha)R_i^2}{4(\alpha-1)m_*}\,Q_0[W'] .
$$
第一步仅舍去相应的删标余量 $\sigma_i D_i C_i\ge0$，第二步配方并用
$q_i^2\le (Q_0)_{ii}Q_0[W']$ 和 $(Q_0)_{ii}\le (1+1/\alpha)R_i^2$。径向分部积分给出 $\sum_i R_i=m_*-\alpha$。因 $0\le R_i\le1$，将上式按 $\delta$ 在 $C$ 的有效叶上相加，补回 $Q_0$，用 (8) 即得 (1)。

## 去掉相邻边的强度限制

对 $N\ge3$ 使用[加权星叶比较](../infrared/weighted-leaf.md)，有
$$
             Q_{A_*}(\mathbf1,e_i)
              \succeq\frac56\,\frac{r_i-m_*}{(r_i+m_*)^2}\,Q_0 .
                                                                         \tag{9}
$$
这里 $r_i$ 是叶方差乘 $\alpha$。$C$ 这一组的残差含有一份共同方差 $\delta$，故
$$
             \sum_{i\in C}\frac{r_i-z}{(r_i+z)^2}
                                 \ \ge\ -\frac1\delta
                                 \qquad(z>0).                          \tag{10}
$$
事实上左边是 $e$ 为固定单位向量时
$r\mapsto\log F_C(r^2/2)$ 在 $r=\sqrt{2z}$ 的二阶导数。将公共增量先留至最后，有
$$
        F_C(r^2/2)
          =\int_{\mathbb R^N}
              F_{\rm rem}(|y|^2/2)\,
              \frac{e^{-|y-r e|^2/(2\delta)}}{(2\pi\delta)^{N/2}}\,dy
$$
其中 $F_{\rm rem}$ 非负。对数二阶导数就是相应重权后 $e\cdot y$ 的方差除以 $\delta^2$，再减去 $1/\delta$。这证明 (10)。

在 $z=m_*$ 使用 (10)，由 (8) 和 (9)，对任意 $\delta>0$ 均有
$$
             Q_A(\mathbf1,\mathbf1+\delta\mathbf1_C)[W]
                              \ge \tfrac16 Q_0[W']\ge0 .               \tag{11}
$$
若 $C$ 为空直接用公共方向。逼近重根及零叶方差时可一直保持 $C$ 的公共方差 $\delta$ 不变，先对其余增量作树形单根逼近，再加入 $\delta$。所以 (11) 的非负结论传至原图。此处只在第二个源相对第一个源有一个增量层时一次用掉 (10) 的代价。沿任意长的路径直接逐层使用 (9) 还不能得到 (2)。
