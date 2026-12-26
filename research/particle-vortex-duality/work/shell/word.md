# 贯穿删路后任意纵向磁词的损失

**有限图推导，待复核。** 铁磁 XY，任意有限图，非负纵场 $h=u+v$。记 $X_i=\cos\theta_i,\ Y_i=\sin\theta_i$，约定 $u,v$ 的相位速度分别为零和一。下文用一份[实色贯穿](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#记号与抽路)，以及[任意相位的 Rayleigh 比较](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)。结论只需要原图上相应的磁词。特别，混合二点可以用任意两张非负表，不要求局部平方泡图或线的自方差界。

## 一枚纵向词

记 $\mu=\mu_{uv,h}$ 为从 $u$ 至 $v$ 的单色横向路测度，质量 $T=\langle Y_uY_v\rangle_h$。取路后余振幅为 $p$，所有内边、场和插入都乘相应振幅。指定一列可重复顶点 $I=(i_1,\ldots,i_n)$，记
$$
        F=\prod_{a=1}^n X_{i_a},\qquad
        F(p)=\Big\langle\prod_{a=1}^n p_{i_a} X_{i_a}\Big\rangle_{p,h},
        \qquad F_0=F(\mathbf1).
$$
按实色配对在 $F_0$ 的展开中给每枚插入腿加独立标号。记 $\nu_I$ 为除以旧图配分后的测度，质量 $F_0$。$a\leftrightarrow b$ 表示第 $a,b$ 枚插入实际互配，$a\leftrightarrow u,v$ 分别表示接到相应标签的场腿。各项允许重复顶点及重访。

对任意实速度 $d_a$ 有
$$
 \boxed{\begin{aligned}
  0\le \int(F_0-F(p))\,d\mu
       &\le \int\left[
         \sum_{a<b:\,a\leftrightarrow b}(d_a-d_b)^2
         +\sum_{a:\,a\leftrightarrow u}d_a^2
         +\sum_{a:\,a\leftrightarrow v}(d_a-1)^2
                           \right]d\nu_I .
 \end{aligned}}                                                     \tag{1}
$$
左侧的被积函数逐路非负。右侧的速度可在积分后取最优。也可限制为 $d_a=d$。令 $P_u,P_v$ 为 $\nu_I$ 下接至相应场端的插入腿数积分，则
$$
     \int(F_0-F(p))\,d\mu
                    \le\frac{P_uP_v}{P_u+P_v}
                    \le \tfrac14(P_u+P_v)\le n F_0/4 .               \tag{2}
$$
零分母时取零。

## 一次增边

正性来自把 $F$ 写作余弦的正和，并对每项用 Ginibre。为证上界，给两端相位 $0,t$，在作用中增加
$$
       \lambda\prod_a\cos(\theta_{i_a}-t d_a)
         =2^{-n}\lambda\sum_{\sigma\in\{-1,1\}^n}
                 \cos\left(\sum_a\sigma_a\theta_{i_a}
                                  -t\sum_a\sigma_a d_a\right).
$$
每个余弦的角系数都是整数。双副本证明 Rayleigh 的逐因子平方时，只用角是环面的整数线性形式，故此项同样适用。即使有一项的角系数全为零，它对曲率的贡献也非负。于 $\lambda=0$ 取右导数，得到在只转动旧场端的图上
$$
           -\partial_t^2\big|_{0}
                \Big\langle\prod_a\cos(\theta_{i_a}-t d_a)
                                             \Big\rangle_{h(t)}\ge0.
$$
使用实色展开。每条配对路给两个端角之差的余弦，一阶导数为零。分母的负二阶导数除以零角配分是 $T$，分子的对应读数是 (1) 右侧再加 $\nu_I$ 上两端分别为 $u,v$ 的**旧场腿之间**的路径计数积分。后者等于 $\int F(p)\,d\mu$。确实，先标出这条贯穿，改两端为横色，插入词的所有腿均属余图。按[删路的实际配偶](../../../ising-to-o-n/work/xy-cft/arm/distinct.md#有限图)积分即得。于是导数给 (1)。有限图上只对解析配分在实零角附近微分。取相同速度并优化得 (2)。

## 点对和任意非负检验

取 $I=(i,j)$，记
$$
      C_{ij}=\langle s_i\cdot s_j\rangle_h,\quad
      M_{ij}=\langle X_iX_j-Y_iY_j\rangle_h,\quad
      K_{ij}=\langle Y_iY_j\rangle_h,\quad m_i=\langle X_i\rangle_h.
$$
带 $p$ 上标时取余图，仍含读数振幅。$F_0=(C_{ij}+M_{ij})/2$。两枚插入互配的质量为 $K_{ij}$，分别接场的质量为 $M_{ij}$，故 $P_u+P_v=2M_{ij}$。由 (2) 得
$$
 \boxed{\quad
   \int\big[(C_{ij}-C^p_{ij})+(M_{ij}-M^p_{ij})\big]\,d\mu
          \le M_{ij}.
 \quad}                                                             \tag{3}
$$
两个括号分量各自逐路非负。对单点同理有
$\int(m_i-m_i^p)\,d\mu\le K(i,u)K(i,v)/m_i\le m_i/4$。在 (3) 取 $i=j$，第一项就是该点的实际时间 $1-p_i^2$，第二项同时计入余图二荷的损失。

记 $G,G_p$ 为原图、余图各自**撤去纵场**的单分量二点。对任意非负表 $f,\ell$，按矩阵双线性形式记读数，得
$$
 \boxed{\begin{aligned}
   \int |K(f,\ell)-K^p(f,\ell)|\,d\mu
                            &\le M(f,\ell)/2,\\
   \int [\,2(G-G_p)(f,\ell)-M(f,\ell)\,]_+\,d\mu
                            &\le M(f,\ell) \le m_f m_\ell .
 \end{aligned}}                                                     \tag{4}
$$
第一行用 $2K=C-M$，第二行由 $C\ge2G$、$K^p\le G_p$ 推出
$2(G-G_p)\le C-C^p+M^p$。最后一步用[同号荷的乘积界](../../../ising-to-o-n/work/xy-cft/amplitude/split.md#让磁化局部可比)。这些不等式按非负表加权不变。这里没有把 $K^p$ 当作沿每一条路单调的量。

例如 $T>0$，$a>0$，$M(f,\ell)\le b a^2$，$b>0$。在一条真实归一贯穿上有
$$
          \Pr\big((G-G_p)(f,\ell)\ge b a^2\big)
                  \le \frac{M(f,\ell)}{T b a^2}.                    \tag{5}
$$
与[确定线及体窗](../../../ising-to-o-n/work/xy-cft/arm/rotor.md#确定线和体窗的混合损失)比较，阈值只看这两个表之间的同号荷，允许两张表本身都很集中。若柱中段位于[同号点裂 (2)](../../../ising-to-o-n/work/xy-cft/amplitude/split.md#结论)的弱磁化区，$w\le\epsilon_0 a_s$，两表为概率，所有交叉点距至多 $r\le s$，则用该文记号有
$$
             M(f,\ell)\lesssim w^2 d_s/d_r ,
             \qquad d_s=b_s/a_s^2 .
$$
这里用 $D_2>2\Delta$ 的正则变化处理比 $r$ 更短的距离。因而 $r\ll s$ 时还能取得点裂的幂次收益。对一批预定表可加权或求和。只给出按原图选定的检验，若要看完路径再任取一条测试线，仍要控制这一族的总代价。第二行的撤场项也仍保留同号荷阈值。
