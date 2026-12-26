# 正场横向核的极大值与弱端的磁化

**有限图推导，待复核。** 在任意有限铁磁 XY 图上沿第一轴施加非负场 $h$。各点允许有任意振幅 $p_i\in[0,1]$，在键、场和读数中同时计入。记 $z_i=X_i+\mathrm iY_i=p_i e^{\mathrm i\theta_i}$，
$$
 m_i=\langle X_i\rangle,\quad K_{ij}=\langle Y_i Y_j\rangle,\quad
 H_{ij}=\langle z_i z_j\rangle,\quad
 J(y;i,j)=-\partial_{h_y}K_{ij}.
$$
由[正场配偶 (1)](../../lee/partner.md#两次独立配对)及[同号实路](../amplitude/source.md#把二荷窗的矩带入正场)，
$$
        Kh=m,\quad 0\le J(y;i,j)\le m_y K_{ij},
            \qquad 0\le H_{ij}\le m_i m_j .
$$

## 比值不等式

取 $f\ge0$ 非零，$m_i>0$ 于其支撑。记
$$
      A_y=\frac{K(y,f)}{m_y},\qquad
      D=\max_{i\in\operatorname{supp} f}\frac{K(i,f)}{m_i}.
$$
对所有 $m_y>0$ 的点，
$$
 \boxed{\qquad
     A_y^2\le 2D A_y+\frac{J(y;f,f)}{m_y},
       \qquad A_y\le 2D+\sqrt{K(f,f)} .
 \qquad}                                                           \tag{1}
$$
任意非负混合外端 $y$ 同样成立。与[零场二点势](../../embedding/transfer.md#二点势的极大值估计)在增广图上的直接应用相比，右端没有磁化的乘积。特别地，若 $m_i\ge m>0$ 于支撑，$f$ 是概率并且 $\max_{i\in\operatorname{supp} f}K(i,f)\le e^2m^2$，则
$$
                    K(y,f)\le(2e^2+e)m_y m .                       \tag{2}
$$
这里的 $m_y$ 是同图真实值，允许远小于 $m$。

先取全部点振幅和场严格正。从[一枚场端的份额 (3)](../conductance/partner.md#一枚场端)取根 $y$，$L_i$ 表给定重数和标号后根开迹在 $i$ 的条件平均份额。在有振幅情形将该份额乘 $p_i^2$，两式即为
$$
 \begin{aligned}
   m_y\,\mathbb E_y L_i&=m_i K_{iy},\\
   m_y\,\mathbb E_y L_i L_j
     &=K_{ij}\partial_{h_y}H_{ij}+H_{ij}J(y;i,j).
 \end{aligned}
$$
第二式利用 $\langle X_i X_j\rangle=K_{ij}+H_{ij}$ 消去两项 $K_{ij}\partial_{h_y}K_{ij}$。这里读两个条件平均的乘积，不读同一条开迹的两次实际访问。

又有
$$
                  \partial_{h_y}H_{ij}
                         \le K_{iy}m_j+K_{jy}m_i .                 \tag{3}
$$
事实上在 $\langle z_i z_j X_y\rangle$ 中按 $X_y$ 腿的真实配偶分类。接 $z_i$ 或 $z_j$ 时，内积为一，抽出该路后在余图的单腿磁化至多为原值。接到实际场腿时，抽路后的同号矩由 Ginibre 至多为 $H_{ij}$，故这部分至多 $m_y H_{ij}$，从导数中抵消。标签重合不改变分类。

对 $\sum_i f_i L_i/m_i$ 用 Jensen，再用 (3) 和 $H_{ij}\le m_i m_j$，
$$
  m_y A_y^2
       \le 2\sum_i f_i K_{iy}\frac{K(i,f)}{m_i}+J(y;f,f).
$$
这就证明 (1)。零场坐标和零振幅按连续性处理。若 $m_y=0$，在条件 $m_i>0$ 于支撑下 $K(y,f)=0$，可由连续性将乘回 $m_y$ 的第二式传至此处。混合外端在第一式除去分母后用加权 Cauchy 即可。

## 对稀疏点表的分解

若 $m_i\ge m>0$ 于点集 $I$，$w_i\ge0$ 支于 $I$，记 $W=\sum_i w_i$。对任何非负核 $B$ 逐项支配 $K$，例如任一补边后的撤场核，及任意 $d>0$，均有
$$
 \boxed{\quad
 \frac{K(y,w)}{m_y}
 \le \left(\frac{2d}{m}+\sqrt d\right)W+
    \frac{2}{m}\max_{i\in I}
               \sum_j w_j(B_{ij}-d)_+
       +\sqrt{W\max_{i\in I}\sum_j w_j(B_{ij}-d)_+} .
 \quad}                                                            \tag{4}
$$
这是 (1) 的直接截断，$W=0$ 时右端取零。若 $B_{ij}\lesssim a_l^2$ 对距离至少 $l$ 的点对成立，取 $d=C a_l^2$ 就只在半径 $l$ 内付额外代价。此式允许 $w$ 和 $I$ 在任一已读开路的余图上选取。它没有给出稀疏项的逐路小量。
