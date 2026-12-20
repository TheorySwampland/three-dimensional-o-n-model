# 高斯核的配平代价控制加入独立噪声后的输运

## 结论

取任意紧集 $E\subset\mathbb R^d$ 上的概率 $p,q$。用[层边缘变分式](action.md#记号)的 $S(p,q)$，核取
$$
                 K(x,y)=e^{-\beta|x-y|^2/2},\qquad \beta>0.
$$
它与 $e^{\beta x\cdot y}$ 的差别仅为单侧权，故 $S$ 相同。特别地，在真实自由柱上取 $d=N|B|$，下面的常数与截面大小无关。记 $W(x,dz)=\mathcal N(x,\beta^{-1}I)(dz)$，写 $Wp$ 表示给 $p$ 的样本加此独立噪声，$Wf(x)=\int f(z)W(x,dz)$。

**定理。** 对任意可测 $f$ 满足 $0<c\le f\le C<\infty$，
$$
               q(W\log f)-p(\log Wf)\le 2S(p,q).                    \tag{1}
$$
而且存在一份耦合 $\gamma$，两边缘为 $p,Wq$，满足
$$
         D\big(\gamma\Vert p(dx)W(x,dz)\big)\le2S(p,q).             \tag{2}
$$
所以对于普通欧氏平方代价的 Wasserstein 距离，
$$
 \boxed{\quad
 D(Wq\Vert Wp)\le 2S(p,q),\qquad
 W_2^2(Wp,Wq)\le\frac4\beta S(p,q).
 \quad}                                                             \tag{3}
$$
所有结论均可交换 $p,q$。也可把噪声方差增至任意 $v\ge1/\beta$，(3) 的右边保持不变，只须在两侧再加同分布噪声，对输运用同一噪声。

## 一　把中点记录移到另一端

沿用[配平表示 (6)](action.md#一配平和单层代价)的 $\alpha_p,\alpha_q,\Lambda$。取 $\psi_x$ 为 $\mathcal N(x,(4\beta)^{-1}I)$ 相对 Lebesgue 测度密度的平方根，得
$$
 \psi_x(z)\psi_y(z)\,dz=K(x,y)\,
      \mathcal N\big((x+y)/2,(4\beta)^{-1}I\big)(dz).
$$
特别按右侧高斯抽 $z$ 时，$2z-x$ 的律恰为 $W(y,\cdot)$。

在第一槽取
$$
            A_x(z)=\sqrt{\frac{f(2z-x)}{Wf(x)}} .
$$
对自耦合的两个值 $x,x'$，有
$$
 \int \psi_x(z)\psi_{x'}(z) A_x(z) A_{x'}(z)\,dz
   \le K(x,x')\sqrt{\frac{Wf(x')Wf(x)}{Wf(x)Wf(x')}}=K(x,x').
$$
这是对中点高斯用 Cauchy。故 $\int\psi_x A_x\,d\alpha_p(x)$ 在 $L^2(dz)$ 中范数至多一，而 $\int\psi_y\,d\alpha_q(y)$ 范数为一。取内积，再在交叉的中点高斯上用 Jensen，得
$$
            \int\exp\{\tfrac12(W\log f(y)-\log Wf(x))\}
                                  \,d\Lambda(x,y)\le1 .
$$
以最优耦合 $\Gamma_{p,q}$ 作熵试验便得 (1)。只用 $p(\log Wf)\le\log(Wp)(f)$ 已可推出 (3) 的熵界。

## 二　恢复一份条件输运

给 $\mathbb R^d$ 一个有限可测分割 $B_1,\ldots,B_m$，删去零 Lebesgue 测度的格子，置 $r_i=(Wq)(B_i)$，$k_i(x)=W(x,B_i)$。各 $r_i>0$，在紧集 $E$ 上 $k_i$ 连续且有正下界。最大化
$$
             \sum_i a_i r_i-\int\log\sum_i k_i(x)e^{a_i}\,dp(x).
$$
取 $\max a_i=0$ 不损失一般性。若有分量趋于负无穷，第二项有界而第一项趋于负无穷，故有极大点。此函数对共同平移不变，因此在不加约束的空间中各偏导也为零。置
$$
             \gamma_m(dx,dz)=p(dx)W(x,dz)
                 \frac{\sum_i e^{a_i}\mathbf1_{B_i}(z)}
                            {\sum_i k_i(x)e^{a_i}} .
$$
第一边缘是 $p$，第二边缘的分割概率为 $r_i$。其相对熵就是上面的最大值，由 (1) 取 $f=\sum_i e^{a_i}\mathbf1_{B_i}$ 至多为 $2S(p,q)$。

取在越来越大立方体上网格趋零、其余并为一格的分割。第二边缘趋于 $Wq$，故耦合紧，任一弱聚点由熵下半连续性满足 (2)。

## 三　平方代价

为给出 (3) 的常数，可直接在第二节每个 $\gamma_m$ 上作布朗运动构造。给定 $x$ 后写 $z=x+\beta^{-1/2}B_1$，$B$ 原为标准布朗运动。按第二节的条件密度 $g_x(B_1)$ 改变其路径律，条件密度有与 $x$ 无关的正上下界，允许依赖分割。令
$$
 g_{x,s}(v)=\mathbb E[g_x(v+\sqrt{1-s}\,\xi)],
 \qquad b_s=\nabla\log g_{x,s}(B_s),\quad s<1 ,
$$
其中 $\xi$ 为标准高斯。新律下 $B_s-\int_0^s b_r\,dr$ 为布朗运动。确实 $g_{x,s}(B_s)$ 是原律下的密度鞅，对它与 $B_s$ 的乘积作 Itô 公式即得新律下的鞅补偿，括号不变。再对其对数作 Itô 公式，
$$
      \tfrac12\mathbb E_{\rm 新}\int_0^s |b_r|^2 dr
                   =\mathbb E_{\rm 新}\log g_{x,s}(B_s).
$$
先在远离一的区间计算，送 $s\uparrow1$ 用有界密度鞅收敛。对 $x$ 平均后右侧为 $\gamma_m$ 的条件熵，至多 $2S(p,q)$。用补偿后的布朗终值生成另一份记录，其律为 $Wp$。两份记录的平方距离均值至多
$$
              \beta^{-1}\mathbb E_{\rm 新}\int_0^1|b_r|^2\,dr
                              \le 4S(p,q)/\beta .
$$
取联合律弱聚点，平方代价下半连续，得到 (3)。

## 四　真实相邻层的后果

在[变分路径](action.md)上写 $\omega_j=Wp_j$，有
$$
         W_2^2(\omega_i,\omega_j)
                 \le\frac4\beta(j-i)\sum_{l=i+1}^j s_l
                         \qquad(0\le i<j\le L).
$$
例如若 $\delta$ 为一组不交固定窗内的多项式读数，还可逐个窗由 (1) 直接取得平方和估计。确切地，设每窗的 $P_a$ 为同一个固定次数、固定系数界的自旋坐标多项式，取 $\widehat P_a=e^{-\Delta/(2\beta)}P_a$。指数级数在该次数后截断，$W\widehat P_a=P_a$。对任意实数 $c_a$，把 $c_a\widehat P_a$ 截到 $[-1,1]$ 记作 $G_a$，则对球面自旋的乘积空间上任一输入 $x$，
$$
 |W G_a(x)-c_aP_a(x)|\le C c_a^2,\qquad
                \log W e^{G_a}(x)\le c_a P_a(x)+C'c_a^2 .
$$
因为给定输入后去偏多项式二阶矩一致有界。对 (1) 取 $f=\exp(\sum_a G_a)$，同一 $x$ 下不交窗噪声独立，优化所有 $c_a$ 得
$$
                  \sum_a |p(P_a)-q(P_a)|^2\le C S(p,q).
$$
中点法不需要 $p,q$ 自身是 Gibbs 律。不过 (3) 是对加噪声后距离的上界，单凭它还不能反过来控制跨两步的 $S$。
