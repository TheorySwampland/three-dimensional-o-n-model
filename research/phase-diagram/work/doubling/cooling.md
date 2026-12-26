# 按两端实际磁化减弱各条冻结符号边

研究推导，待复核。取任意有限图上自由边界 Ising，边强 $J_{ij}\ge0$，非负场表 $H_i$，单位符号均值记为 $m_i$。以下先作逐张确定记录的比较。所用非齐次微分式沿用[两份流的证明 (4)–(6)](../resample/hot.md#删去高磁化点后的整个行和)，参见 [Aizenman–Barsky–Fernández，第 3 节](https://webspace.science.uu.nl/~ferna107/papers/_87_ABF_JSP.pdf#page=14)。

## 用一张磁化表得整张零场行和

令 $\bar G$ 是下述边强的自由零场符号二点，
$$
     \boxed{\qquad
       \bar J_{ij}=J_{ij}\sqrt{(1-m_i^2)(1-m_j^2)} .
             \qquad}                                                  \tag{1}
$$
则每一点都有
$$
     \boxed{\qquad
          \sum_j \bar G(i,j)H_j
                    \le \frac{m_i}{\sqrt{1-m_i^2}} .
             \qquad}                                                  \tag{2}
$$
这里用于减弱的是原图上**有场**的一份确定性均值表。即使没有空间对称，(2) 的右端也只用当前起点的一次均值。

以 $\lambda\ge0$ 为参数，取 $H_i(\lambda)=e^{-\lambda}H_i$，让每条无向边分别满足
$$
 \dot J_{ij}(\lambda)=-J_{ij}(\lambda)
             \big(m_i(\lambda)^2+m_j(\lambda)^2\big),\qquad
                   J_{ij}(0)=J_{ij}.
$$
右端的均值按当前的边、场重算。右端局部光滑，边强留在紧区间且原正边在有限时间不为零，所以有全程解。由所引的微分不等式
$$
 m_x\le\sum_y H_y\partial_{H_y} m_x+m_x^3+
       \sum_{\{i,j\}}J_{ij}(m_i^2+m_j^2)\partial_{J_{ij}}m_x
$$
逐时刻直接得到 $\dot m_x\le-m_x+m_x^3$。有限图有限参数下 $m_x<1$。因此
$$
 \frac{m_x(\lambda)}{\sqrt{1-m_x(\lambda)^2}}
       \le e^{-\lambda}\frac{m_x}{\sqrt{1-m_x^2}},
 \qquad
 \int_0^\infty m_x(\lambda)^2\,d\lambda
                          \le-\tfrac12\log(1-m_x^2).
$$
第二式把第一式平方后解出 $m_x(\lambda)^2$ 再积分。于是 $J_{ij}(\lambda)\ge\bar J_{ij}$。在均值的第一式左侧先只保留分子，再按 Griffiths 将全部边降至 (1)。乘 $e^\lambda$ 后送至无穷，有限图在零场的线性响应给出 (2)。

## 三维冻结记录

在最大度六的格盒上取 $0<r_i\le1$，$J_{ij}=(\beta+s)r_i r_j$，$H_i=h r_i$，$\beta$ 取正紧区间，$0<s,h\le1$。由单点条件场界，
$m_i\le\tanh(6(\beta+1)+1)<1$。因此 (2) 给出
$$
     \sum_j\bar G(i,j)r_j\le C m_i/h,\qquad
     \sum_j\bar G(i,j)\le1+C m_i/h\le C'/h.
$$
第二行和去掉振幅只需在 $j\ne i$ 的终点单点切割，
$\bar G(i,j)\le\sum_{k\sim j}\bar J_{kj}\bar G(i,k)$，再用度数上界。将 $\bar J_{ij}$ 进一步截到
$\widetilde J_{ij}=\min(\beta r_i r_j,\bar J_{ij})$，两行和仍成立，且
$$
 \boxed{\begin{aligned}
     w_{ij}:=\log\frac{\beta r_i r_j}{\widetilde J_{ij}}
      &=\left[\frac{-\log(1-m_i^2)-\log(1-m_j^2)}2
                         -\log(1+s/\beta)\right]_+\\
      &\le C\left[(m_i^2-cs)_++(m_j^2-cs)_+\right].
 \end{aligned}}                                                       \tag{3}
$$
末式只用 $-\log(1-m_i^2)\le C m_i^2$ 及 $\log(1+s/\beta)\ge c_1s$。可将 $c$ 取到不超过[高磁化点 (1)](../resample/hot.md#结论)所用 $c_0^2$。故只有接触那些高点的边才可能减弱，每处相对费用按其磁化平方计，不随 $h\downarrow0$ 发散。边保持正的固定比例。相比把高点全部删除，这一步允许在控制零场行和的同时保留逐边路径比较。
