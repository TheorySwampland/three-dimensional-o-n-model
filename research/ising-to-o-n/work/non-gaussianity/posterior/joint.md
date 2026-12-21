# 一份高斯场同时生成精确钉扎和全盒带噪观测

沿用[高斯辅助场](latent.md)的半径、模型和记号，仍要求 $X_s/X_R\lesssim(s/R)^{3/2}$（$s\le R$），$X=X_R$ 满足 $X/R^{3/2}\to\infty$，沿本列磁场极限均高斯。$N=R^3$，$m=N/X$。固定总盒 $\Lambda=RQ\cap\mathbb Z^3$。与原来一样，先抽点集 $S$，各点独立、$p_i\le T/X$。

在读取 $S$ 的真实角度之外，对全部格点同时给出
$$
             Y=\sqrt{t/X}\,z_\Lambda+Z ,
$$
其中 $t\ge0$ 固定，$Z$ 为独立标准圆复高斯。这一规范在[整表条件熵](trace.md)中对应实精度参数 $2t$。令 $P_S^{\rm all}$ 表示固定抽中点后的联合律。

## 联合生成法

取[局部平滑](latent.md#高斯协方差的局部平滑)中的平均核 $f_{r_i}$。构造一份中心圆复高斯场 $\Phi$，协方差为全格 $G$，并取独立标准圆复高斯 $Z'$。令
$$
        \widehat Y=\sqrt{t/X}\,\Phi_\Lambda+Z',\qquad
              L=\mathbb E[\Phi\mid\widehat Y].
$$
在每个抽中点使用
$$
       \xi_i=L_i+\sum_x f_{r_i}(x)(\Phi_{i+x}-L_{i+x}) .              \tag{1}
$$
给定 $\xi$ 后，独立按[单点密度 (1)](latent.md)给出角度。保留这些角度和 $\widehat Y$，记联合律为 $Q_S^{\rm all}$。则
$$
          \boxed{\qquad
             \mathbb E_S\|P_S^{\rm all}-Q_S^{\rm all}\|_{\rm TV}
                          \longrightarrow0 .
                \qquad}                                            \tag{2}
$$
其中只平滑看完 $\widehat Y$ 后的剩余场。这样 $\xi_i$ 与整个观测向量的交叉协方差保持为 $\sqrt{t/X}\,G_{i,\Lambda}$。两种报告可以使用同一批格点，不要求空间间隙。

## 平滑对交叉矩阵的影响

用 $G$ 也表示在 $\Lambda$ 上的限制。记 $\mathcal E$ 为从 $S$ 到全格的点质量嵌入，$\mathcal F$ 为把每个点质量换成上述平滑核的映射。这里矩阵下标 $*$ 表示全格，星号作上标表示共轭转置。令
$$
   A=X^{-1/2}G_{\Lambda,*}\mathcal E,\quad
   A'=X^{-1/2}G_{\Lambda,*}\mathcal F,\qquad
   B=X^{-1/2}K_{\Lambda,S},\quad K=(I+GP)^{-1}G ,
$$
$P$ 为概率对角阵。由[行和估计](likelihood.md#线性预测的四次和)有
$$
         \|A\|_{\rm HS}+\|B\|_{\rm HS}=O_{\mathbb P}(\sqrt{\log(2R)}),
         \qquad \|A\|_{\rm op}+\|B\|_{\rm op}=O_{\mathbb P}(1).
$$
第二项可用 $0\le K\le G$ 和 $G^2\le C X G$，再用[抽中子矩阵算子界 (4)](latent.md#抽样后取逆和取逆后抽样)。

存在固定 $\delta>0$，有
$$
                  \|A'-A\|_{\rm op}=O_{\mathbb P}(R^{-\delta}).       \tag{3}
$$
为证此式，置 $r=R^\alpha$，用[同一谱锥插值](latent.md#高斯协方差的局部平滑)配合单尺度增长得到
$$
   |(A'-A)_{x i}|
       \le X^{-1/2} H(x-i),\quad
   H(v)= C\frac{X}{\sqrt N}\,
        (1+|v|_\infty)^{-3/2}
       \min\!\left(1,\left(\frac{C r}{1+|v|_\infty}\right)^k\right).
$$
这里可将 $k$ 选得大于三。距离大于 $2r$ 时用消矩和 $k$ 阶导数，轴值上界取 $C X s^{-3/2}/\sqrt N$。近处用同一幂核本身。当距离小于两倍实际平滑半径时，用 $\|f_{r_i}\|_\infty\le C r_i^{-3}$ 在平滑球上求和得到所述上界。故
$\|H\|_1\le C X (r/R)^{3/2}$，$\|H\|_2^2\le C(X^2/N)\log(2R)$。令 $H$ 同时表示卷积矩阵，$D$ 表示抽中指示的对角阵。所需算子范数平方至多为 $H D H^*/X$ 的范数。其均值矩阵的范数至多 $C\|H\|_1^2/X^2$，与均值之差的预期 Hilbert–Schmidt 范数平方至多 $C N\|H\|_2^4/X^3=O(X\log^2(2R)/N)$，用 $X\le C R^2$ 即得 (3)。

令 $F=\mathbb E[\xi\xi^*]$，$F_0=\mathcal F^*G_{*,*}\mathcal F$ 为不作条件化时的平滑协方差。按高斯回归，
$$
    F-F_0=t\left[
       A^*(I+tG/X)^{-1} A
          -(A')^*(I+tG/X)^{-1}A'\right].
$$
故 (3) 和两个 Hilbert–Schmidt 界给 $\|F-F_0\|_{\rm HS}=o_{\mathbb P}(1)$。因而[高斯辅助场 (3)](latent.md)的所有结论仍成立，具体地
$$
   \sum_{i\in S} F_{ii}^3=o_{\mathbb P}(1),\qquad
   F=V+D_F+o_{{\rm HS},\mathbb P}(1),\quad \|F\|_{\rm op}=O_{\mathbb P}(1),
                                                                    \tag{4}
$$
其中 $D_F=\operatorname{diag} F$，$V=G_{S,S}-I$。

## 两个回归公式

有
$$
 \boxed{\begin{aligned}
       \|A(I+F)^{-1}-B\|_{\rm HS}&=o_{\mathbb P}(1),\\
       \|(G-K)/X-A(I+F)^{-1}A^*\|_{\rm HS}&=o_{\mathbb P}(1).
 \end{aligned}}                                                     \tag{5}
$$
先看 $B(I+V)-A$，第 $(x,i)$ 项乘 $\sqrt X$，在 $i\in S$ 时为
$$
              K_{xi}-G_{xi}+\sum_{j\in S\setminus\{i\}} K_{xj}G_{ji}.
$$
条件于 $i$ 抽中，偏差为 $-p_i K_{xi}$，按所有行列求平方和并还原倍率后的期望至多 $C N^2/X^4=o(1)$。方差之和至多
$$
       X^{-1}\sum_{x,i,j}p_i p_j |K_{xj}|^2 G_{ji}^2
                      \le C(X/N)\log^2(2R)=o(1).
$$
再有 $\|B D_F\|_{\rm HS}^2\le C\log(2R)m^{-1}\sum_i F_{ii}^2=o_{\mathbb P}(1)$，由 $|S|=O_{\mathbb P}(m)$、(4) 和 Hölder。结合 (4) 及 $\|B\|_{\rm op}=O_{\mathbb P}(1)$ 给 (5) 第一项。第二项只需控制 $(G-K)/X-B A^*=K(P-D)G/X$，这里 $D$ 是抽中指示。按抽签独立性，其 Hilbert–Schmidt 范数平方期望至多
$$
            X^{-2}\sum_i p_i\sum_x |K_{xi}|^2\sum_y G_{iy}^2
                     \le C(X/N)\log^2(2R).
$$

## 条件律的比较

先将 (1) 所用的高斯联合律按[单点分母抵消](latent.md#平移后的单点密度)倾斜，倾斜只用 $\xi$，再给角度。由 (4) 及该文后两节，这一步在总变差下代价趋零，且倾斜后的角度边缘与真实边缘总变差趋零。事实上那里的证明只要求 (4)，未使用 $F$ 额外的形状。

给定倾斜后取出的角度 $z_S$，对联合高斯配方，得到 $\widehat Y$ 的条件律为
$$
   \mathcal N_{\mathbb C}\!\left(
      \sqrt t\, A(I+F)^{-1}z_S,\
            I+t G/X-t A(I+F)^{-1}A^*\right).
$$
在真实资料下，[整表条件熵 (1)](trace.md)给出 $Y$ 的条件律在平均总变差中接近圆复高斯，其均值为 $\sqrt t\, B z_S$ 加均方趋零的修正，协方差为 $I+t K/X$ 加 Hilbert–Schmidt 范数趋零的修正。这里使用了[顺序似然 (2)](likelihood.md)中从实际精度 $p_i/(1-p_i)$ 换到 $p_i$ 的计算。协方差修正也可由逆差恒等式给出，未除 $X$ 时算子范数为 $O(1)$，故归一后平方和至多 $C N/X^2=o(1)$。

用 (5) 比较两份高斯，协方差均至少为 $I$ 且有一致上界。均值比较在给定抽签后按真实角度积分，因 $\mathbb E[z_S z_S^*\mid S]=G_{S,S}$ 的算子范数依概率有界，(5) 第一项足够。由高斯相对熵公式和 Pinsker，两份条件高斯的总变差在真实资料下依概率趋零，因有界也在平均中趋零。结合角度边缘的总变差比较即得 (2)。
