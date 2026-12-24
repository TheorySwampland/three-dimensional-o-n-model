# 相对四阶亏损与磁振幅下降同阶时的四次 Laplace

**研究推导，待复核。** 用[递减磁振幅](radial.md)的三维最近邻、固定有限 $N\ge2$、偶周期磁化率端点 $\beta_*$ 及其零场平移不变态，先送热力学极限。假设 W，即按方差定标的磁极限均满足 Wick 四点公式。以下研究相对四阶亏损的累计量不能忽略时，一阶修正的分布形式。保留 O$(N)$ 的全部颜色。

## 假设与结论

令 $M_i,d_i$ 如前引文，写
$$
       m_i=(M_i-M_{i+1})/M_i,\qquad h_i=d_i/M_i^2 .
$$
有 $0\le h_i\lesssim m_i<1$ 且 $h_i\to0$。确实用固定光滑非负大窗支配 $d_i$，其方差除 $M_i$ 有界，由[普通窗的上界 (5)](radial.md#四阶的带权和)；方差相对亏损趋零即 W 的用途。此处也可以直接把所有固定光滑大窗的这个小量作为假设。

考虑一列有限整数段 $I=[a,b)$，使
$$
               H=\sum_{i\in I}m_i\longrightarrow\infty,
                       \qquad \sum_{i\in I}h_i\gtrsim H .           \tag{1}
$$
可去掉一段初始下标使 $a\to\infty$。在 $2^i\le t<2^{i+1}$ 的尺度用普通磁窗
$$
          X_t^\alpha(f)=\frac{1}{\sqrt{M_i}\,t^{5/2}}
                           \sum_{x\in\mathbb Z^3}f(x/t)s_x^\alpha .
$$
用 $\mathcal U_t^{\alpha\beta\gamma\delta}$ 表示四枚这种磁窗的四阶累积量，作为四个位置的多线性分布。取固定非负光滑大窗 $\phi$，令
$$
      J=-\tfrac13\int_{2^a}^{2^b}
             \mathcal U_t^{1111}(\phi,\phi,\phi,\phi)\frac{dt}t,
        \qquad
      \mathcal U_I=J^{-1}\int_{2^a}^{2^b}\mathcal U_t\frac{dt}t .
$$
$\phi$ 足够大则 $J\asymp H$。可选子列使 $\mathcal U_I$ 收敛到非零的、共同平移不变、立方对称、次数为 $-2$ 的温和分布 $\mathcal U$，仍保留[两对变量的正性](../summable/average.md#两对变量的正性)。写
$$
                  \mathcal F=\Delta_1\Delta_2\Delta_3\Delta_4\mathcal U .
$$
则 $\mathcal F$ 的支撑包含在三种两对重合的并集里。更确切地，有
$$
 \boxed{\quad
   \mathcal F^{\alpha\beta\gamma\delta}
      =\sum_{12\mid34}
        \delta(x_1-x_2)\delta(x_3-x_4)\,
                   C_{\alpha\beta,\gamma\delta}\,B(x_1-x_3),
                  \qquad B(x)=\tfrac12\Delta |x|^{-2} .
       \quad}                                                       \tag{2}
$$
总和按三种无序分对各取一次，同时置换颜色和位置。$B$ 在原点以外等于 $|x|^{-4}$。$C$ 是对称矩阵空间上的 O$(N)$ 不变半正定型，允许为零，故有 $u,v\ge0$ 使
$$
      C_{\alpha\beta,\gamma\delta}
       =u\,\delta_{\alpha\beta}\delta_{\gamma\delta}
        +v\left[\frac{\delta_{\alpha\gamma}\delta_{\beta\delta}
                         +\delta_{\alpha\delta}\delta_{\beta\gamma}}2
                  -\frac{\delta_{\alpha\beta}\delta_{\gamma\delta}}N\right].
$$
这最后一步只需四阶的三种颜色收缩。以下证明到分布的支撑、分离反射正性和传递界，再用[两对重合的分类](junction.md)。由[三个位置的导数](shadow.md)和[剩余项消失](nonzero.md)，还可恢复原来的四阶分布，并得到 $u+v>0$。

## 取尺度平均

取 $\phi$ 在足够大盒内为足够大常数。对给定几何的任何四个实窗，按[四窗界 (1)](../summable/average.md#两对变量的正性)，$\mathcal U_t$ 至多是 $C m_{i+l}$ 乘四窗一致范数之积。这里 $l$ 为按大盒所需固定的整数，可把高度固定倍数另提到外面。确实在更大二进尺度的亏损上用 $d_{i+l}/M_{i+l}^2\lesssim m_{i+l}$，同一位移的振幅比有常数界。对 $\phi$ 的下界由非负窗单调性直接用 $h_i$，所以 $J\asymp H$。相同的上界还可换成 $C h_{i+l}$，在 $i\to\infty$ 时对每个固定几何趋零。

在固定实倍率 $s>0$ 下，改用 $st$ 的单位时除连续缩放以外仅多 $M_{i'}/M_i$ 的固定次幂，$i'=\lfloor\log_2(st)\rfloor$。这个幂与一的差至多 $C_s\sum_{|l|\le C_s}m_{i+l}$，因为每一步的比有正下界。故它在四阶平均中的误差为 $o(1)$，用 $\sup_{i\ge a-C_s}h_i\to0$ 及 $\sum_{i\in I}m_{i+l}\le H+|l|$ 即得。改上下端点的误差也是 $o(1)$。由[齐次平均](../summable/average.md#齐次极限)的证明可取共同分布聚点，次数 $-2$，代入四个 $\phi$ 得 $-3$。共同平移用格点取整，格步单位的误差对固定光滑窗按 $O(1/t)$ 支付。温和性可按固定大盒的 $K^{10}$ 放大再用刚证的倍率相容性。对任一盒内的多元光滑紧支测试，按 Fourier 级数引入各位置的光滑截断，有限阶导数即控制乘积测试的系数绝对和。因而上述估计和收敛都可用于一般测试。

## 可以略去的尺度

可把 $I$ 上的积分限制在一批二进子区间 $i\in I'$，使对每个固定 $l$ 有
$$
       \max_{i\in I'} m_{i+l}\to0,\qquad
              \sum_{i\in I\setminus I'} h_{i+l}=o(H) .              \tag{3}
$$
确实先固定整数 $K$，略去 $|l|\le K$ 中有一个 $m_{i+l}\ge1/K$ 的位置。被略去数目至多 $K(2K+1)(H+K)$。再令 $K\to\infty$ 充分慢，使用 $h_j\to0$ 即得。故取相同的 $J$，在这些子区间上仍得到原分布 $\mathcal U$。在 $I'$ 内，任一固定范围的平移下标所需的 $m$ 之和也可记作 $\sigma_i$，则 $\sup\sigma_i=o(1)$，$\sum_{I'}\sigma_i=O(H)$。下文每个固定几何只使用一份这样的和。

## 四枚带星插入

星号表示在 $X_t^\alpha$ 的窗上作用格距 $1/t$ 的 Laplace 差分，包括 $t^2$ 因子。普通窗的方差有界；带星窗在固定正间隙的反射平方至多 $C\sigma_i$，由[轴向界](../summable/laplacian.md#离开原点的界)和 [相对费用 (1)](radial.md#结论)。在四阶平均上将星号改成连续 Laplace 的误差为零极限，因为差窗的一致范数为 $O(t^{-2})$。对有固定光滑界的窗族同样成立。

若有一处可由坐标面或面对角面单独隔开，在该处用一枚星号的反射范数 $C\sqrt{\sigma_i}$。另三枚全取星号后，扣去三种同侧二点收缩乘剩余单腿，正如[一侧三枚](../summable/double.md#一侧一枚另一侧三枚)。其反射平方至多
$$
         C\left(\sigma_i^3+\sigma_i^2+\sigma_i^{3/2}\right).
$$
确实每一枚跨侧的纯二点都有两枚星给出 $O(\sigma_i)$。含四阶累积量的分拆还须有一枚跨侧二点，故共付 $O(\sigma_i^2)$。六阶用[六窗估计 (2)](../summable/average.md#六阶)。所以四阶累积量是 $O(\sigma_i^{5/4})$，在所取平均下趋零。四点互异时由[四点的外露几何](../summable/expose.md#三种所需的几何)存在这样的单点。恰有一对相等时，若每个非常数坐标两端各占两枚，重合对迫使其它两点也相等；否则有外露单点。三点相等时同样有外露单点。因此只剩两对重合及总重合，后者已包含在前者中。

## 两对的反射和传播

对两个在同一侧的带星窗取中心化乘积
$$
                  Y=X_t^\alpha(f)^* X_t^\beta(g)^*
                      -\langle X_t^\alpha(f)^* X_t^\beta(g)^*\rangle .
$$
固定几何下，与两窗有正比例间隙的反射平方至多 $C\sigma_i$，因为除四阶累积量外只剩两个跨侧二点的乘积 $O(\sigma_i^2)$。对任意固定两窗的线性组合也成立。镜侧再给一对时，中心化配对与四阶累积量只差这两个跨侧二点的乘积，它在 (3) 后的归一平均下消失。故极限 $\mathcal F$ 关于第一对和第二对之间的反射是半正定的。所取镜面可用坐标整面、半整面或面对角面，移动至所要的连续位置，取整误差仍按四窗上界消去。

对固定半径盒内的两窗组和距其 $s\gg1$ 处的另一组，由[远面传播 (2)](../../continuity/prediction.md#结论)有
$$
                      |\langle Y Y'\rangle|\lesssim\sigma_i/s .
$$
取极限后，$\mathcal F$ 对两个平滑点对测试的配对为 $O(1/s)$。这包括每对各用一个二变量光滑测试，仍可用绝对可和的 Fourier 展开，常数只依赖固定盒和有限阶导数。平移、镜射、旋转测试时只须在各自盒的坐标中保留同样的导数界。于是满足[分离分类](junction.md#条件与结论)的全部条件，该文给出 (2)。
