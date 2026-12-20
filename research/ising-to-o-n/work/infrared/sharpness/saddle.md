# 互补半径上的两个配比和鞍函数

在[径向方程](../radial.md)的有限连通图上，保留该页全部记号。特别地 $a_{ij}=J_{ij}/2$，$F(t)$ 为平面角配分，$D(t)$ 为剩余分量配分乘上半径先验密度，
$$
 [G,H]=\frac{\int G(t) H(t)\,dt}{\int F(t)D(t)\,dt}.
$$
在开盒中令
$$
                 x_i=U_i/V_i,\qquad y_i=A_i/B_i .
$$
假设两组源各至少有一个正点。以下测试 $f$ 实值，在 $p$ 的支撑上为零，且 $q_i>0$ 于 $f$ 支撑及其一步邻域。这里指点集支撑，不要求所有点都加正源。考虑 $x$ 凸、$y$ 凹的二元实函数 $\phi$，导数连续至所涉值域，记 $\phi_i=\phi(x_i,y_i)$。

## 双侧耗散

置
$$
 \begin{split}
 d^x_{ij}&=\phi(x_j,y_i)-\phi_i-(x_j-x_i)\phi_{x,i},\\
 d^y_{ij}&=\phi_j+(y_i-y_j)\phi_{y,j}-\phi(x_j,y_i).
 \end{split}
$$
这两量均非负。精确式为
$$
\begin{aligned}
 &\sum_i q_i f_i^2\left\{
       [F(x_i\phi_{x,i}-\phi_i),B_i]
       +\tfrac12[V_i(\phi_i-y_i\phi_{y,i}),D]\right\}\\
 &\quad+\sum_{ij}a_{ij}
        [V_j(f_i^2d^x_{ij}+f_j^2d^y_{ij}),B_i]\\
 &=\sum_{ij}a_{ij}(f_i^2-f_j^2)[V_j\phi(x_j,y_i),B_i].
\end{aligned}                                                        \tag{1}
$$
边和为双向。可不定义所有项都乘零的点处的配比。

**证明。** 在 $p_i=0$ 处，
$$
 \begin{split}
 \partial_i x_i&=\frac{-q_i F x_i+\sum_j a_{ij}V_j(x_j-x_i)}{V_i},\\
 \partial_i y_i&=\frac{q_i D y_i/2-\sum_j a_{ij}B_j(y_j-y_i)}{B_i}.
 \end{split}
$$
逐项积分 $f_i^2\partial_i(V_i B_i\phi_i)$，总和为零。将含 $V_i B_j$ 的边项交换 $i,j$，每个 $a_{ij} V_j B_i$ 的系数成为
$$
 f_i^2(\phi_i+(x_j-x_i)\phi_{x,i})
       -f_j^2(\phi_j+(y_i-y_j)\phi_{y,j}).
$$
插入 $\phi(x_j,y_i)$ 即得 (1)。分部只取固定有限图。$V_i\ge q_i t_i$，$U_i/t_i$ 有界。在另一侧，给定半径后的无场 $Y$ 二点满足
$$
  \frac{B_i}{D}\ge q_i\frac{1-t_i}{N-2},\qquad
  \frac{A_i}{D}\le C(1-t_i).
$$
前式保留同点项，后式由在 $i$ 做一次单点积分得到，条件均值关于长度平方在零处为 $O(1-t_i)$，因为邻场强度有界。同点二阶矩本身也满足这个界。因此 $x_i,y_i$ 在所需点上有界，$V_i B_i$ 在该点两端消失。可在内缩盒上分部再用上述界和径向方程过极限。

## 只依赖两个配比之商

取
$$
       \phi(x,y)=xy\Lambda(x/y) .
$$
设 $r=x/y$，直接求导得
$$
 \phi_{xx}=2\Lambda'(r)+r\Lambda''(r),\qquad
 \phi_{yy}=r^3\Lambda''(r),\qquad
 x\phi_x-\phi=\phi-y\phi_y=x^2\Lambda'(r).
$$
所以只要 $\Lambda$ 递增、凹且 $r^2\Lambda'(r)$ 不减，(1) 左侧全部非负。一个有界例子是
$$
     \Lambda(r)=\frac{r-c}{r+c},\qquad c>0.
$$
此时两个源项中同现的函数为
$2c x^2y^2/(x+cy)^2$，两个耗散为
$$
 d^x_{ij}=
   \frac{2c^2 y_i^3 (x_j-x_i)^2}{(x_i+c y_i)^2(x_j+c y_i)},\qquad
 d^y_{ij}=
   \frac{2c x_j^3 (y_i-y_j)^2}{(x_j+c y_j)^2(x_j+c y_i)} .
$$
二者用开盒表达即可。该 $\phi$ 在闭象限连续可微。右侧边读数变成
$$
           \left[ U_j\frac{U_j B_i-c V_j A_i}{U_j B_i+c V_j A_i}, A_i\right].
$$
这里 $c=1$ 时分子正好是两个混合读数的差，分母则是它们的和。加常数到 $\Lambda$ 不改变 (1)，因为 $[U_j,A_i]=[U_i,A_j]$。

## 饱和函数

另取 $s>0$，令 $h_s(z)=z/(s+z)$，记 $\alpha_i=h_s(x_i),\ \delta_i=h_s(y_i)$，取
$$
        \phi(x,y)=xy(h_s(x)-h_s(y)).
$$
则 (1) 变为
$$
 \begin{aligned}
  \mathcal L&=s\sum_i q_i f_i^2
       \left([F\alpha_i^2,A_i]+\tfrac12[U_i\delta_i^2,D]\right),\\
  \mathcal G&=\sum_{ij}a_{ij}\left\{
      f_i^2[(U_j+sV_j)(\alpha_j-\alpha_i)^2,A_i]
        + f_j^2[U_j(\delta_j-\delta_i)^2,A_i+sB_i]\right\},\\
  \mathcal L+\mathcal G&=
        \sum_{ij}a_{ij}(f_i^2-f_j^2)[U_j(\alpha_j-\delta_i),A_i].
 \end{aligned}                                                       \tag{2}
$$
例如 $x\phi_x-\phi=sy h_s(x)^2$，而 $z h_s(z)$ 在 $u$ 处作一次展开到 $v$ 的余项为 $(s+v)(h_s(u)-h_s(v))^2$。这也给出一般的叠加原则，正组合的两侧耗散可一并保留。

对 $f\ge0$ 定义
$$
      R=\sum_{i<j}a_{ij}(f_i^2-f_j^2)
       \frac{\int (U_j A_i-U_i A_j)
            (\alpha_i+\alpha_j-\delta_i-\delta_j)\,dt}{2\int FD\,dt} .
$$
则有绝对常数 $C$ 使
$$
    \boxed{\quad
      \mathcal L+\tfrac12\mathcal G
       \le R+C\sum_{i<j}a_{ij}(f_i-f_j)^2 M_i M_j ,
        \qquad M_i=[U_i,D].
    \quad}                                                          \tag{3}
$$
将 (2) 中的 $\alpha_j-\delta_i$ 写成
$(\alpha_i+\alpha_j-\delta_i-\delta_j)/2+
(\alpha_j-\alpha_i+\delta_j-\delta_i)/2$。第一项合并方向给 $R$。在第二项对 $\alpha$ 差使用 $|f_i^2-f_j^2|\le2f_i|f_i-f_j|+(f_i-f_j)^2$，对 $\delta$ 差用 $f_j$ 代替 $f_i$。一次平方项由 Young 不等式吸入 $\mathcal G/2$，其余用两个预测都在 $[0,1]$，以及
$$
          [U_j,A_i]=\tfrac12\langle z_i z_j\rangle
                         \le\tfrac12 M_i M_j .
$$
最后一步是[同号比较](../../center-plane/charge.md#全图的二阶符号)。

$R$ 在每条边上的第一个因子均值为零，故可将后一因子减去逐边任意常数。还需控制它和两个预测的局部偏差之相关。仅有两个预测各自的边差耗散，不能在 (3) 中去掉 $R$。
