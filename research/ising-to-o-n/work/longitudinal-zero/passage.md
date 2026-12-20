# 钉扎集扩张时的角导数与首击

取任意有限铁磁圆周图，边权为 $b_{ij}\ge0$，平行边相加。记 $s_j=(\cos\theta_j,\sin\theta_j)$，参考测度是逐点均匀概率，权重为
$$
       \exp\left(\sum_{\{i,j\}}b_{ij}s_i\cdot s_j\right).
$$
无场两点点积均值记为 $G_{ij}$。允许一个顶点 $o$ 接任意大的边，固定其方向后就是非负齐向外场。其余点的度数界只在明说时使用。

给定非空顶点集 $R$ 上所有角，令 $I$ 为其补集。对 $x\in R,\ y\in I$，以下构造正核 $W^R_{xy}$，它是 $R$ 上角的函数。记 $D_y=\sum_z b_{yz}$。主要结论是
$$
 \begin{gathered}
    W^{\{x\}}_{xy}=G_{xy},\qquad
    0\le \mathbb E[W^S_{xy}\mid\theta_R]\le W^R_{xy}
            \quad(x\in R\subset S,\ y\notin S),\\[2mm]
    |\partial_{\theta_x}\log\rho_y(\theta_y\mid\theta_R)|
                  \le 4\pi e^{3D_y}\,W^R_{xy} .                         \tag{1}
 \end{gathered}
$$
这里 $\rho_y$ 是关于圆周均匀概率的条件密度。第二行对每一组角成立，右端不含 $\theta_y$。因而在任意多处逐点揭示角，固定 $x,y$，实际角导数都受同一非负上鞅控制。

## 带实平面场的开路

为每点附加因子 $p_i\in[0,1]$，即边权改为 $p_i p_j b_{ij}$。设固定 $\theta_R$ 后积分 $I$ 的未归一权为 $Z_R(p)$，含 $R$ 内的边。对 $i,j\in I$ 写 $K_p^R(i,j)$ 为[实平面场的带端开路](../embedding/association/probe-root.md#任意有限铁磁-xy-图)中 $U_{ij}/2$，其场为 $p_i\sum_{a\in R}p_a b_{ia}s_a$。换言之，把两枚标记腿都取形式的垂直方向，配对分母和内部圈数保持二维。只有两腿在 $I$ 内相连的项有贡献。所引结果给出
$$
      |\operatorname{Cov}(v\cdot s_i,w\cdot s_j\mid\theta_R)|
                           \le K_p^R(i,j)
                \qquad(|v|=|w|=1) .                                  \tag{2}
$$
这一步针对任意实平面场，未将不同的已知角换成齐向场。

以下只用到开路本身的径向展开和 (2)。写 $p'=p^{i,t}$ 表示将 $p_i$ 乘 $\sqrt t$，其它不变。有
$$
 \begin{aligned}
 Z_R(p)K_p^R(i,j)
   &=\frac{\mathbf1_{i=j}}2\int_0^1 Z_R(p')\,dt\\
   &\quad+\sum_{k\in I}\frac{p_i p_k b_{ik}}2
        \int_0^1 t^{\mathbf1_{i=j}/2} Z_R(p')K_{p'}^R(k,j)\,dt .
 \end{aligned}                                                        \tag{3}
$$
这是[圆盘逐步削弱](../lee/transverse.md#有限图证明)的形式垂直方向版本。直接核对时，在 $i$ 处先配第一枚标记。它可在 $i=j$ 时接第二枚，或接一条通向 $k\in I$ 的边，把标记移到 $k$。接外场腿给零。去掉这一对后若该点还有 $2d$ 条腿，配对分母的比为 $1/(2d+2)=\int_0^1t^d\,dt/2$，其中留在原地的第二枚标记须单独乘 $\sqrt t$。这正是 (3)。绝对收敛可把全部场改取其长度并同向后用有限图指数展开控制。

定义
$$
   W^R_{xy}(p)=\sum_{k\in I}p_x p_k b_{xk} K_p^R(k,y),
   \qquad W^R_{xy}=W^R_{xy}(\mathbf1) .
$$
将 (3) 从 $y$ 展开，有
$$
 \begin{aligned}
   Z_R(p) W^R_{xy}(p)
    =\frac{p_y}2\int_0^1 Z_R(p')
       \left(p_x b_{xy}+\sum_{k\in I}p_k b_{yk} W^R_{xk}(p')\right)dt,
                 \qquad p'=p^{y,t}.                                   \tag{4}
 \end{aligned}
$$
迭代后是从 $y$ 出发首次在 $x$ 进入 $R$ 的游走，每步减小出发点因子，终止项为非负权乘最后的 $Z_R$。在 $R$ 内作任何角变化时，游走的裸权不变。余项趋零可用[原逐步削弱的阶乘界](../lee/transverse.md#有限图证明)，这里保留未归一化 $Z_R$。固定图上 $Z_R K_p^R$ 一致有界，每点共出发 $k$ 次时，只取各步出发的 $p$ 因子和 $dt/2$，积分至多为 $1/k!$。

## 上鞅

在 $W^R$ 的 (4) 中只保留首次进入 $R$ 以前不经过 $S\setminus R$ 的部分。它恰是 $\mathbb E[W^S_{xy}\mid\theta_R]$，因为这批游走不改变 $S\setminus R$ 的因子，终止的 $Z_S$ 积掉这组角就成为 $Z_R$。被舍去的每项也非负。相同证明给出任意初始 $p$ 的结论，条件律相应使用该 $p$。

另有
$$
                 \mathbb E[s_y\mid\theta_R]
                           =\sum_{x\in R}W^R_{xy}s_x .                 \tag{5}
$$
按实平面向量配对，单枚标记在 $y$，其路必接到某个 $s_x$，去掉终止边所得部分正是上式的 $K^R_{\mathbf1}$。亦可直接对这枚标记用圆盘散度并迭代 (4)。仅给定 $x$ 时整体旋转给 $W^{\{x\}}_{xy}=G_{xy}$。合起来得到 (1) 第一行。若 $x=o$，固定 $\theta_o=0$ 后结论不变。

一个逐点的粗上界是
$$
      W^R_{xy}\le
          \exp\left(4\sum_{a\in R\setminus\{z\}}D_a\right)G_{xy}
                      \qquad(z\in R).                                \tag{6}
$$
比较任意两组角时，先整体转动使 $z$ 的角相同。每项终止配分和总分母各改变至多 $\exp(2\sum_{a\ne z,\ a\in R}D_a)$ 倍。再按真实 $\theta_R$ 平均即可，特别可以放过一个任意大的鬼点。

## 单点条件角

置 $S=R\cup\{y\}$，$J=I\setminus\{y\}$，并记
$$
   A^S_{xy}(p)=p_xp_y b_{xy}+
      \sum_{k,l\in J}p_xp_k b_{xk}\,K_p^S(k,l)\,p_l p_y b_{ly}.
$$
对 $\log Z_S(\mathbf1)$ 作两个端角的混合导数，直接边至多给 $b_{xy}$，其余是两组内部线性读数的协方差。由 (2)，
$$
       |\partial_{\theta_x}\partial_{\theta_y}
                    \log Z_S(\mathbf1)|\le A^S_{xy}(\mathbf1) .        \tag{7}
$$
用 $d\sigma_y=d\theta_y/(2\pi)$。在 (4) 中走出 $y$ 后禁止回到 $y$，即对余程用已证的上鞅比较。令 $p'=\mathbf1^{y,t}$，得到
$$
 \begin{aligned}
   Z_R(\mathbf1)W^R_{xy}
    &\ge \frac12\int_0^1\int
           Z_S(p') A^S_{xy}(p')\,d\sigma_y\,\frac{dt}{\sqrt t}\\
    &\ge\frac{e^{-D_y}}2\int
           Z_S(\mathbf1) A^S_{xy}(\mathbf1)\,d\sigma_y .               \tag{8}
 \end{aligned}
$$
第二行对 $Z_S A^S$ 中每个 $Z_S K^S$ 用 (3)。游走全在 $J$ 内，裸权中恰好由末端边提出一个 $\sqrt t$，直接边亦然。每项终止配分只因 $y$ 的边变弱而至少保留 $e^{-D_y}$。积分端点 $t=0$ 按连续延拓理解。

最后 $\rho_y=Z_S/Z_R\ge e^{-2D_y}$，且 $\partial_{\theta_x}\log\rho_y$ 在这份条件律下均值为零。故其绝对值不超过沿整个圆周的全变差，由 (7) 至多为
$$
       2\pi\int A^S_{xy}(\mathbf1)d\sigma_y
           \le 4\pi e^{3D_y} W^R_{xy}.
$$
这证明 (1)。尤其
$$
    \mathbb E\left[\sup_{\theta_y}
            |\partial_{\theta_x}\log\rho_y(\theta_y\mid\theta_R)|\right]
                        \le 4\pi e^{3D_y}G_{xy}.
$$
这里平均对已知角的真实边缘律作。任意由已读角决定的下一个揭示点，只要始终保留 $x$ 且尚未揭示 $y$，对固定这对端点仍有相同的上鞅比较。它只给一阶矩，不能在逐层输运中直接当作每步条件二阶矩的上界。
