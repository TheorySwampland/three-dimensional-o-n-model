# 有号纵向扰动下中性荷的两侧比较

**有限图定理，研究推导待复核。** 在任意有限零场铁磁 XY 图上，令 $X_i=\cos\theta_i,\ Y_i=\sin\theta_i$。给第一坐标加任意实多项式相互作用，包括任意有号的场、一对多和重复点。外部偶词的变化由正系数上盖下的非中性词控制，**包括中性词变化的负部**。后者不能从逐项绝对值上界直接相减。这里使用没有受扰的第二坐标。

## 有限图比较

原权为 $\exp\sum_{i<j}J_{ij}\cos(\theta_i-\theta_j)$，$J_{ij}\ge0$。记
$$
  H_b(X)=\sum_T b_T\prod_{i\in T}X_i,\qquad |b_T|\le c_T ,
$$
$T$ 为有限多重集，项数有限。下标 $b,c,0$ 分别指乘 $e^{H_b}$、乘 $e^{H_c}$ 和原来的归一概率。对偶数 $m\ge2$ 枚带标号的格点 $x_1,\ldots,x_m$，可以重合，记
$$
      A_\sigma=\exp\left(\mathrm i\sum_{j=1}^m \sigma_j\theta_{x_j}\right),
      \quad M_b(\sigma)=E_b A_\sigma,\quad
      \sigma_j=\pm1,\quad h(\sigma)=\sum_j\sigma_j.
$$
各期望均为实数。对任意两组系数 $b,b'$ 被同一 $c$ 上盖，有
$$
 \boxed{\quad
       \sum_{h(\sigma)\equiv0\ (4)}
                  |M_b(\sigma)-M_{b'}(\sigma)|
          \le 4\sum_{h(\sigma)\equiv2\ (4)} M_c(\sigma).
       \quad}                                                        \tag{1}
$$
特别地，对 $b'=0$ 把 (1) 左侧改成**全部**号表之和，右侧常数四保持不变。对任意实向量 $v_j$ 于是有
$$
 \boxed{\quad
   \left|(E_b-E_0)\prod_j (v_j\cdot s_{x_j})\right|
       \le 2\prod_j |v_j|\,
           E_c\left[\prod_j X_{x_j}-\prod_j Y_{x_j}\right] ,
       \qquad s_i=(X_i,Y_i).
       \quad}                                                        \tag{2}
$$
尤其二点有
$$
  -2 E_c\cos(\theta_i+\theta_j)
       \le (E_b-E_0)\cos(\theta_i-\theta_j)
       \le E_c\cos(\theta_i+\theta_j).                               \tag{3}
$$

这把[整色真记录的横向下界及磁词亏损](../risk/axis.md#横向下界)从一组点的全钉上盖推广到任意有限强度的有号纵向多项式。尤其允许报告和测试落在同一点，比较只付实际的一、二次剂量，可在固定物理报告表上先取格距极限。

## 先比较纵向振幅

记 $r_i=|X_i|,\ u_i=(1-r_i^2)^{1/2}$。给定这些振幅后，两色符号独立。第二色为零场 Ising，耦合 $J_{ij}u_i u_j$。第一色的符号 $\eta_i$ 有权
$$
       \exp\left(\sum_{i<j}J_{ij}r_i r_j\eta_i\eta_j
                          +\sum_T b_T r_T\eta_T\right),
       \qquad r_T=\prod_{i\in T}r_i,\quad \eta_T=\prod_{i\in T}\eta_i .
$$
记两份符号配分为 $Z_b(r)$ 和 $W(u)$。振幅的律对原乘积先验的密度正比于 $Z_b(r) W(u)$。

有以下两个事实。

* 在 $c$ 下振幅律正关联。确实在第一色，任意不同坐标的 $\partial_i\partial_j\log Z_c$ 均非负。由配分微分，它是非负系数乘符号词期望与符号词协方差的和，使用多自旋铁磁 Griffiths 不等式。$W$ 对 $u$ 同理，再同时反向换元至 $r$。故由 FKG 得正关联。可先限在开区间的紧子区间内再取极限。
* $Z_b(r)/Z_c(r)$ 关于每个 $r_i$ 递减。对所有符号词都有 $|\langle\eta_T\rangle_{b,r}|\le\langle\eta_T\rangle_{c,r}$，这是[字符比较](../concentration/tilt.md#开边平均可以先取)，原边耦合在两边相同。逐项对 $\log Z_b$ 和 $\log Z_c$ 求导，原边项已被上盖。新增项的导数为 $b_T(\partial_i r_T)\langle\eta_T\rangle_{b,r}$，由 $|b_T|\le c_T$ 亦被上盖。重复点不影响此论证。

给定 $r$ 的横向词期望为 $\prod_j u_{x_j}$ 乘第二色 Ising 符号词期望。它非负并随 $r$ 递减，且不依赖 $b$。在 $c$ 下用它与上述配分比的正关联，得到
$$
                     E_b\prod_j Y_{x_j}\ge E_c\prod_j Y_{x_j}.       \tag{4}
$$
在这里有号的第一色不必满足任何正关联。

## 从横色取回逐个中性词

逐项有 $|M_b(\sigma)|\le M_c(\sigma)$。给出适用于多项式的证明。每个 $X$ 单项式都是带非负系数的整数角余弦之和。原边也已是这样的余弦，把各项分开编号。对两个独立 Haar 角表作 $\theta=\alpha+\delta,\ \theta'=\alpha-\delta$，在第一份放上盖，第二份放有号权。每项的合指数是
$$
       (c+b)\cos T(\alpha)\cos T(\delta)
                  +(b-c)\sin T(\alpha)\sin T(\delta),
$$
其中 $T$ 是相应整数线性型，系数满足 $c\ge |b|$。待比较的两余弦之和或差分别是两余弦的乘积乘二或两正弦的乘积乘负二。展开指数后积分为同一个单表积分的平方。正弦总数为奇数时由反射为零，其余项的系数非负。除以两个正配分函数即得比较。

令 $D_b(\sigma)=M_c(\sigma)-M_b(\sigma)\ge0$。展开横向词的每一枚正弦，准确有
$$
             E_b\prod_j Y_{x_j}
                 =2^{-m}\sum_\sigma (-1)^{h(\sigma)/2}M_b(\sigma).
$$
由 (4) 得
$$
       \sum_{h\equiv0\ (4)}D_b
              \le \sum_{h\equiv2\ (4)}D_b
              \le 2\sum_{h\equiv2\ (4)}M_c .                       \tag{5}
$$
对 $b'$ 同用即得 (1)。$b'=0$ 时 $M_0$ 在非中性词为零，故 (5) 对 $b'$ 的末项可去掉二，而 $h\equiv2\pmod4$ 上的绝对差之和至多 $\sum_{h\equiv2}M_c$。这给全部号表版本。对每个 $v_j\cdot s_{x_j}$ 作角荷展开，每项系数模恰为 $|v_j|/2$。再用 $\prod X-\prod Y$ 在 $h\equiv2\pmod4$ 上的系数 $2^{1-m}$ 即得 (2)。当 $m=2$，两中性项相等，(5) 分别给 $0\le D_b(+,-)\le 2M_c(+,+)$ 和 $0\le D_0(+,-)\le M_c(+,+)$，故有 (3)。

## 有限剂量的用途

例如在格点上用实向量系数 $a_i$ 读 $L=\sum_i a_i X_i$，加独立标准高斯噪声。给定任意报告 $y$，后验有
$$
                      H_b=y\cdot L-|L|^2/2.
$$
若 $t_i\ge |a_i|$，可以直接用
$$
                  H_c=|y| X_t+X_t^2/2,\qquad X_t=\sum_i t_i X_i .
$$
保留各报告坐标时还可用 $\sum_j (|y_j|X_{t_j}+X_{t_j}^2/2)$，$t_{j,i}=|a_{i,j}|$，不增加不同窗之间的人工连边。于是任意实偶词的条件变化由 (2) 的非中性项控制。这里纵向二次项的负号以及可能相反的窗符号都允许。
