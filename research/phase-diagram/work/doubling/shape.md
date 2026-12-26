# 固定截面只加倍一个周期的能量差

研究推导，待复核。三维最近邻单位球面铁磁，固定 $2\le N<\infty$。取横截面 $\mathbb T_L^2$，$L$ 为二次幂，时间周期 $rL$，$r\ge1$ 为固定整数，$V=rL^3$。记零场配分为 $Z_{L,r}$，体压强为 $p$，时间单步对称转移为 $K$，最大特征值为 $\lambda$。层内相互作用分给两侧各半，积分用球面概率先验。写
$$
 \begin{aligned}
     D_{L,r}&=\log Z_{L,r}-rL^3p,\qquad
     C_L=L\log\lambda-L^3p,\\
     H_{L,r}&=\log\operatorname{Tr}(K/\lambda)^{rL}
                     =D_{L,r}-r C_L .
 \end{aligned}
$$
$C_L$ 是时间先趋于无穷时，长 $L$ 的一段对体压强的超额。以下在有序点取 $m=m_*(\beta)$、$\rho$ 为体刚度、$A=m^2/\rho$。记
$$
    d=\frac{N-1}{2},\quad
    c_N=\frac{2^{(N-3)/2}\Gamma(N/2)}{\sqrt\pi},\quad
    c_*=\frac1{2\pi}\sum_{n\in\mathbb Z^2\setminus\{0\}}\frac1{|n|^3},
    \quad B_r=-2\sum_{n\in\mathbb Z^2\setminus\{0\}}
                                      \log(1-e^{-2\pi r|n|}).
$$

## 结论

在每个有序点，
$$
 \boxed{\begin{aligned}
       D_{L,r}&=d\,[\log(\rho L/r)+ r c_* + B_r]-\log c_N
                                          +O_r(L^{-\eta}),\\
       C_L&=d\, c_*+o(1),\\
       H_{L,r}&=d\,[\log(\rho L/r)+B_r]-\log c_N+o_r(1).
 \end{aligned}}                                                       \tag{1}
$$
首式的 $\eta>0$ 可以在给定有序紧区间上固定。取 $L\to\infty$ 后才可增大 $r$。此处无须知道低能谱是否还有额外分支。

记 $e_{L,r}=V^{-1}\partial_\beta\log Z_{L,r}$，$e_{L,\infty}=L^{-2}\partial_\beta\log\lambda$，均为每点三个正向最近邻点积的均值之和。取任意两个有序点 $\alpha,\gamma$，容许中间经过无序点，
$$
 \boxed{\begin{aligned}
 \lim_L\int_\alpha^\gamma r L^3(e_{L,r}-e_{L,2r})\,d\beta
                          &=\tfrac d2\log(\rho_\gamma/\rho_\alpha),\\
 \lim_L\int_\alpha^\gamma r L^3(e_{L,r}-e_{L,\infty})\,d\beta
                          &=d\log(\rho_\gamma/\rho_\alpha).
 \end{aligned}}                                                       \tag{2}
$$
这使[能量差判据](../thermal/excess.md)可以在完全相同的横截面上使用，后面用[两张观测的似然](lag.md)分解第一行。若 $\alpha$ 所在分支有有限右端，先取上述极限再令 $\gamma$ 从分支内趋向右端，两行均趋于负无穷。式 (2) 只用 (1) 的端点值，没有对余项微分或把有序紧区间的估计用到右端。

## 固定长宽比的场估计

说明[立方常数项推导](../thermal/casimir.md)在本几何上的修改。该推导所用的有序态分类限于平移不变态，可参照 [Barez 定理 1、2](https://hexagonmath.org/pdf/2612.07648v1#page=1) 及[已有输入](../../input/README.md)。全程在周期盒上计算，未使用任意边界的唯一性。

在 $h_\pm=L^{-2\pm\delta}$ 之间加齐次场，$\delta>0$ 固定且充分小。$M_{L,r}$ 表示场方向单点均值，$Q,P_\parallel$ 为一根横轴及纵轴的中心化谱，$k=2\pi(j/r,n)/L$ 取在格频基本域内，$n\in\mathbb Z^2$。有
$$
 \begin{aligned}
       P_\parallel(k)&\le C_r L^{1+2\delta},
                 &M_{L,r}-m&=O_r(L^{-1+3\delta}),\\
       Q(k)&=\frac{A}{|k|^2+mh/\rho}
                          +O_{r,\epsilon}(L^{4/3+O(\delta)+\epsilon}),\\
       \partial_h M_{L,r}
          &=\frac{d A^2}{m^2 V}\sum_k\frac1{(|k|^2+mh/\rho)^2}
                          +O_{r,\epsilon}(L^{6/7+O(\delta)+\epsilon}).
 \end{aligned}                                                       \tag{3}
$$
另对 $0\le h\le h_+$，$b=|V^{-1}\sum_i s_i|^2$ 的任一固定阶中心化范数为 $O_r(1/L)$。列出几何有关的步骤，以便沿用原推导。

* [有限盒比较 (6)](../thermal/spectrum.md#从有限周期传到体谱)已按有界长宽比逐轴加倍，$\sqrt{h_+}L=L^{\delta/2}$ 足以吸收任意固定幂。因此在 $h_+$，$Q,M_{L,r},D_{L,r}$ 分别与体横向谱、体磁化、零的差小于任意负幂。最后一项也可用 $0\le D_{L,r}\le rD_{L,1}$，由各轴正转移的迹范数单调性得到。
* 在[整盒模长 (1)](../thermal/round.md)中，固定精度的经验集中只用体积和最短周期发散，非零频高斯支配的逆 Laplace 范数为 $O_r(L^2)$，低频和按同一网格计数，故模长偏离固定量的概率仍为 $O_r(e^{-c_rL})$。条件导数与局部电阻所用块及符号尾都以最短边截断。需要改写的[分级分部 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/weighted.md)先按原铺砌做到 $r$ 个 $L$ 立方块，再把各块均值运到全图均值。具体地，将一块均匀单位质量的 $1/r$ 份依次运到其余各块，按时间方向的 $L^2$ 条直线均分，每条线上每边用流至多 $C_r/L^2$。总共 $O_r(L^3)$ 条边，原乘子证明逐项给出 $C_rL^{-1/2}(\sum_{C:\,\text{边长 }L}\|b(C)\|_{2p}^2)^{1/2}$ 的额外费用，此处 $b(C)$ 是该文的源和。最后一项仍为全图源除以 $\sqrt{hV}$。由此对整盒模长、[实源下的矩 (2)–(5)](../thermal/finite.md#实倾斜下的矩)以及纵向磁窗的分部，只有中间层多了一个尺度 $L$。其估计与原来最大的中间层相同。局部线性和的支撑若跨多个 $L$ 块，取至多 $O_r(1)$ 个块，零和条件仍在全图项上使用。故 $b$ 的结论及 (3) 首行成立。
* [横向谱估计](../thermal/casimir.md#纵向响应的离散主项)中，实倾斜下的中心化自旋记为 $\xi$。各级 $n<L$ 的平方频带不变，最后直接留下
$$
          \mathcal A_L(\xi)=\tfrac12\sum_x
                  \left|L^{-3}\sum_{i\in x+[0,L)^3}\xi_i\right|^2 .
$$
    它替代立方盒中单一零模。由实源下的线性和界，其任一固定阶范数至多 $C_r V L^{-1+\delta}$，其乘子的频率归一和仍为 $L^{-3}$。所以实轴插值所用的顶层均值界不变。相位合计后对横向谱积分，上端用上一条体谱比较及[体横向倒数](../thermal/inverse.md)，即得 (3) 第二行。
* 对纵向方差取齐次场，用 $M_{L,r}[\sum_i T_i]=-\sum_{n<L}[D_n]-[\mathcal A_L(\xi)]$，$T_i$ 是纵向坐标，方括号为中心化。两级 $n,l\le L$ 的四阶余量除以 $V$ 仍由
$$
             C_{r,\epsilon}L^{O(\delta)+\epsilon}
                      \min\{\sqrt{nl},L^6/(n^3l^3)\}
$$
    控制。前者用各级二阶范数和配对项，后者用乘子归一和及锥管四阶界。顶层涉及非零频时，另一层若非顶层就由其乘子的 $O(\min(1,n^2|k|^2))$ 控制低频，两层都在顶层则非零频平方和除以 $V$ 至多 $C_r L$，零频至多 $C/(Vh^2)$。余下求和及用第二行替换横向谱同[原式 (4)](../thermal/casimir.md#纵向响应的离散主项)，得末行。

## 分离轴向常数

写 $t=mhL^2/\rho$，定义
$$
         G_r(t)=\sum_{(j,n)\in\mathbb Z\times\mathbb Z^2\setminus\{(0,0)\}}
              \frac{e^{-\sqrt t |(rj,n)|}}{4\pi |(rj,n)|},
              \qquad F_r(t)=r\int_t^\infty G_r(v)\,dv .
$$
用热核 Poisson 求和，
$$
       -G_r'(t)=\frac1r\sum_{j,n}
              \frac1{(4\pi^2|(j/r,n)|^2+t)^2}
                                  -\frac1{8\pi\sqrt t}.
$$
从 (3) 末式减去[体纵向系数](../thermal/temperature.md#结论)，从 $h_+$ 积分，照[立方盒式 (5)](../thermal/casimir.md#与体量作差后积分)得到某个 $\eta>0$ 下
$$
 \begin{aligned}
      M_{L,r}(h)-M(h)&=-d A G_r(t)/(mL)+O_r(L^{-1-\eta}),\\
      D_{L,r}(h)&=d F_r(t)+O_r(L^{-\eta}).
 \end{aligned}                                                       \tag{4}
$$
记 $D_{L,r}(h)=\log Z_{L,r}(\beta,h)-Vp(\beta,h)$。第二次积分中体积多出的因子 $r$ 已计入 $F_r$。

将 $G_r$ 中的 $j=0$ 项直接积分。对 $j\ne0$ 先在两条横向轴作 Poisson 求和，横频 $n$ 的项为 $e^{-|rj|\omega_n}/(2\omega_n)$，其中 $\omega_n=\sqrt{4\pi^2|n|^2+t}$。积分后求和得
$$
 \begin{aligned}
 F_r(t)&=\frac r{2\pi}\sum_{n\ne0}
                 \frac{(1+|n|\sqrt t)e^{-|n|\sqrt t}}{|n|^3}
                -2\sum_n\log(1-e^{-r\omega_n})\\
       &=-\log t +r c_* -2\log r+B_r+O_r(\sqrt t).
 \end{aligned}                                                       \tag{5}
$$
第一和的误差按 $|n|=1/\sqrt t$ 分开，用 $1-(1+x)e^{-x}\le\min(1,x^2/2)$。由热核积分扣去常数模也有 $G_r(t)=1/(rt)+O_r(1)$，因扣去常数模后的大时间尾可积。

在 $h_-$ 置 $H_-=V h_-$。(4) 给 $M_{L,r}=m-d/H_-+O_r(L^{-1})$。由横向 Ward 等式，
$$
         \mu_{h_-} b=M_{L,r}^2+(N-1)M_{L,r}/H_-+P_\parallel(0)/V
                        =m^2+O_r(L^{-1}).
$$
对 $0\le H=hV\le H_-$，按[方向积分](../thermal/casimir.md#处理方向积分)使用 $b$ 的中心化范数，$\partial_H\mu_h b=O_r(L^{-2})$，故 $\mu_h b=m^2+O_r(L^{-1})$。单方向积分 $\Phi$ 给
$$
 \begin{aligned}
  \log Z_{L,r}(h_-)-\log Z_{L,r}(0)
      &=\log\Phi(m H_-)+O_r(L^{-\delta})\\
      &=m H_- -d\log(mH_-)+\log c_N+O_r(L^{-\delta}),\\
  V[p(h_-)-p(0)]&=mH_-+O_r(L^{-3\delta/2}).
 \end{aligned}
$$
把这些式子代回 (4)、(5)，$mH_-/t_-=\rho r L$，与 $-2\log r$ 合并得 (1) 首式。

## 先取时间无穷

正转移给 $H_{L,2r}\le H_{L,r}$，故
$$
       \liminf_L C_L\ \ge\
       \lim_L (D_{L,2r}-D_{L,r})/r
               =d c_*-\frac d r(\log2+B_r-B_{2r}).
$$
反向需要 $H_{L,r}\ge d\log(L/r)-O_\beta(1)$，其中常数不随固定整数 $r$ 增长。给出只用真空层均值的证明。

以首特征函数共轭 $K/\lambda$ 得平稳层链 $P$，层均值为 $M_j$。由[层均值总质量及增量 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/coefficient.md#一时间频带与无限格)，
$$
       \mathbb E|M_0|^2\to m^2,\qquad
                     \mathbb E|M_1-M_0|^2\le C_\beta/L^2 .
$$
取光滑截断 $\chi$，在 $[0,m/4]$ 为零，在 $[m/2,1]$ 为一。以实球谐正交归一基 $Y_{q,a}$ 构造 $f_{q,a}=\chi(|M|)Y_{q,a}(M/|M|)$。不同指标正交，共同范数平方 $\mathbb E\chi^2$ 有正下界。由球谐加法公式，归一后有
$$
      1-\langle f_{q,a},P f_{q,a}\rangle/\|f_{q,a}\|^2
                     \le C_\beta(1+q^2)/L^2 .
$$
事实上先把 $a$ 上的单步差平方取平均，单位评价向量在球面上的 Lipschitz 常数至多 $C_N(1+q)$，乘截断后可延至单位球内。再由共同旋转不变性，任一归一基向量的差平方均值等于该平均。

取 $0\le q\le\sqrt{L/r}$，对每个向量的谱测度用 Jensen，$\langle f,P^{rL}f\rangle/\|f\|^2\ge c_\beta>0$，只要 $L$ 对固定 $r$ 足够大。球谐维数合计至少为 $c_N'(L/r)^d$。这证明所需热迹下界，故由 (1) 首式
$$
        \limsup_L C_L\le d c_*+O_\beta(1)/r .
$$
最后才送 $r\to\infty$，得 (1) 另两式。由于 $K$ 的核严格为正，最大特征值单重，固定宽度下可求导。对 $D_{L,r}-D_{L,2r}/2$ 以及 $H_{L,r}$ 分别取端点差，即为 (2) 的两行。
