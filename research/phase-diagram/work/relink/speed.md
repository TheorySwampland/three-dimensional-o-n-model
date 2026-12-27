# 退序边缘的通场路扩散与首达系数

研究推导，待复核。固定 $N\ge3$。三维最近邻单位球面有序点 $\beta$，$\nu_\beta$ 是沿 $T$ 的纯态，令
$$
  m=\nu_\beta T_0,\qquad
  a=\nu_\beta(T_0^2-Y_0^2),\qquad
  b_1=\nu_\beta(T_0T_{\mathbf e_1}-Y_0Y_{\mathbf e_1}),\qquad
  d=3\beta b_1 .
$$
$Y$ 为一根横轴。$d$ 为无限路的格步访问密度，每步布朗扩散常数 $D=\rho/(2d)$，见[联合布朗极限](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/wiener.md)。记 $\eta=\sum_{l\ge1}l p_l$ 为一点的不同通场路数均值，$K_\beta(x)=\nu_\beta(Y_0Y_x)$。

## 任意尺度的上界

在任意固定正紧逆温范围内，只要当前点有序，对全部 $r\ge1$ 有
$$
 \boxed{\quad
    D^{-1}\asymp\eta/\rho\asymp a/\rho
                       \ \le\ C m^2/\rho
                       \ \le\ C' r K_\beta(r\mathbf e_1).
          \quad}                                                    \tag{1}
$$
常数不要求该温区闭包留在有序集内。最右式用[单点反射尺度比较 (6)](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)，有序纯态的横分量已中心化，取向态由正齐次场取得，保持立方对称与所需反射，且平移混合。将远端送至无穷，用[横核主项](../rigidity/harmonic.md)，得到 $m^2/(4\pi\rho)\le C r K_\beta(r\mathbf e_1)$。

$d\le 3\beta m^2$ 用[逐个增加同号腿](../thermal/dissipation.md#正性与单点等式)。$\eta\le d$ 是去重，在正场图上有额外本点场腿的贡献，撤场后消失。另一个方向，可以在一条有标记通场路上按[真重访界](../resample/twist.md#一次真通过)取均值后解除标记。每条路在本点的步数期望至多是到达概率的常数倍，故 $d\le C\eta$。由[全部路的耗时 (3)](residue.md#无场余图)及一根横轴有
$$
       a=1-N\nu_\beta(Y_0^2)=\mathbb E S_0
                          =\sum_{l\ge1} \frac{l}{\alpha+l}p_l,
                          \qquad \alpha=N/2.
$$
由[次数尾和比较](../rigidity/visit.md#每个次数的下界与相对误差)里由同号矩推出的上尾比，$p_1\asymp\eta$ 在所述温区一致。因此得到 (1) 的全部比较。

## 通场路访问格林函数

只从 $x$ 跑[一条通场路](stop.md)，记 $n_y$ 为在 $y$ 的总访问数，终点也计一访，$x\ne y$。极限为周期先趋无穷、再撤去齐次场，固定给定的两个格点。则
$$
    \boxed{\begin{aligned}
        \lim_{|x-y|\to\infty}|x-y|\,\mathbb E_x n_y
                      &=\frac1{4\pi D},\\
        \lim_{|x-y|\to\infty}|x-y|\,\Pr_x(n_y>0)
                      &=\frac{\eta}{2\pi\rho},\\
        \lim_{|x-y|\to\infty}\mathbb E_x(n_y\mid n_y>0)
                      &=\frac d\eta.
    \end{aligned}}                                                  \tag{2}
$$
第一式来自[继续或终止](../thermal/stop.md#固定位置)的有限图读数，撤场后为
$$
             \mathbb E_x n_y
               =\frac{\beta}{m}\sum_{j\sim y}\nu_\beta(Y_xY_y T_j).
$$
按[远窗一次分解](../rigidity/probe.md#两窗只留各自的一次项)，$Y_y T_j$ 的纯态均值在 $T$ 处的梯度是 $b_1 Y$，故第一式右侧为 $6\beta b_1/(4\pi\rho)$。第二式用[首达 (2)](stop.md#全部门槛的同一响应)，第三式相除。三项均在有序紧区间一致，常数可随该区间变化。这里基于固定位置的期望识别，未从布朗弱收敛直接推出格点的格林函数渐近。

## 靠近零磁化集合

记 $Z$ 为 $m_*=0$ 的逆温度集合，$G_b(x)$ 是 $b\in Z$ 处唯一平移不变态的一个实色二点。由[平移不变态的适用范围](../../input/README.md)，沿有序点趋向 $b$ 的纯态在每个固定窗上必趋于此态。由 (1)，
$$
 \limsup_{\beta\to b,\ m>0}\left(D^{-1}+m^2/\rho\right)
           \le C\inf_{r\ge1} rG_b(r\mathbf e_1)=0 .                 \tag{3}
$$
最后一步用[整个零磁化集合上的红外消失 (1)](../../../ising-to-o-n/work/non-gaussianity/summable/uniform.md)，该文的二点是此处的两倍。特别若 $b$ 是有序集边界，亦可用Lean 稿的 [Result.axial_of_boundary](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/0ab588f7/ONModel3D/StatisticalMechanics/PhaseDiagram/Decay/Result.lean) 与 [Threshold.boundary_state](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/0ab588f7/ONModel3D/StatisticalMechanics/PhaseDiagram/Threshold/Result.lean)。这里没有认定 $b$ 为磁化率的第一个端点。

这给出正紧逆温区间上的一致结论
$$
   \boxed{\qquad
   \lim_{t\downarrow0}
     \sup_{\substack{\beta\ \text{有序}\\\operatorname{dist}(\beta,Z)\le t}}
            \big(D^{-1}+m^2/\rho\big)=0 .
        \qquad}                                                      \tag{4}
$$
空集上确界取零。否则取趋于零距离的反例子列，由紧性及[磁化连续性](../pressure/quarter.md#真实磁化)抽出趋于 $Z$ 中一点的子列，与 (3) 矛盾。因此同样有 $D\to+\infty$，(2) 的前两个读数均趋零，第三个仍一致有界且不小于一。

## 有序分支上的检验

若有序分支有有限右端 $b$，内点 $u\in(0,b)$，取任意长的轴向位移，对首达概率 $p_R(\beta)=\Pr_{0,\beta}(n_{R\mathbf e_1}>0)$ 取端点比，则
$$
       \boxed{\quad\lim_{z\uparrow b}\lim_{R\to\infty}
                      \log\frac{p_R(z)}{p_R(u)}=-\infty .\quad}     \tag{5}
$$
同样可用平均访问数之比。这里先取空间极限，未用温度导数可交换性。只要证明任一读数在增大真实逆温时不会损失到任意小的相对量，就能排除退序。压低访问率本身不与布朗极限矛盾，因为它的扩散常数是在固定有序点定义的。
