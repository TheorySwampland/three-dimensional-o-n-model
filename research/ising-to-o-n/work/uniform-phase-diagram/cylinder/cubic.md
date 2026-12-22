# 体三次界控制周期截面的全部整数荷

沿用[平板](slab.md)和[环带](row.md)的模型、记号。固定 $2\le N\le4$，$\beta>0$。取周期正方截面 $B_L$，边长 $L\ge4$，记 $E_L(q)=E_{B_L}(q)$。以下为研究证明，待复核。

## 结论

下列条件等价，常数可依赖 $N,\beta$。
$$
 \boxed{\begin{aligned}
   &g(\mu)=O(|\mu|^3)\qquad(\mu\to0),\\
   &\sup_R\mathcal A_R<\infty ,\\
   &\sup_L g_{B_L}(\mu)=O(|\mu|^3)\qquad(\mu\to0),\\
   &E_L(q)\ge c\min\{|q|^{3/2}/L,|q|\}
                    \qquad(q\in\mathbb Z,\ L\ge4).
 \end{aligned}}                                                       \tag{1}
$$
相同下界也适用于正荷的边际能量乘 $q$，可在最后一行等价替换。对 $N=2$ 已有[圆周荷曲线](../../ising-i/injection/curve.md)及更强的自由侧壁比较。这里由体极限推出有限截面时，三、四分量也不再需要[切边误差给出的荷数限制](../../continuity/charge-test.md#反向所需的范围)。

若满足 (1)，在周期 $b\times c$ 截面 $B$、时间长 $n$ 的长方体上，令 $l=\min(b,c,n)$，$M=bc$，$W$ 为一个旋转平面的时间绕数，$\mathcal H_B(n)$ 为[真空对数热迹](junction.md)。则
$$
 \boxed{\begin{aligned}
 t_n(B)+\mathcal H_B(n)&\le C M/l^2,\\
 0\le\log\mathbb E e^{a W}&\le C(\cosh a-1) M/l^2
                                    &&(a\in\mathbb R),\\
 0\le p_L-p_\infty&\le C/L^3 .
 \end{aligned}}                                                       \tag{2}
$$
$p_L$ 是周期立方体每点压强，$p_\infty$ 是体压强。对长宽比有界的长方体，$lE_B(1)$ 一致远离零。由[整层谱隙等式](gap.md)，相距 $r$ 步的真空过去和未来间最大相关至多为 $e^{-c r/l}$。这些结论均有 (1) 的前提。

## 一　有限图的倍增

对任意有限连通截面、$2\le N<\infty$，
$$
             E_B(2q)\le4 E_B(q)\qquad(q\ge1).                        \tag{3}
$$
在有限长自由端柱上取两端同址的 $z^q,\bar z^q$ 插入，$z=X+\mathrm iY$，记归一化二点为 $C_q$。给定平面外坐标，条件值是两端半径乘积的 $q$ 次幂乘相应圆周字符二点。由[双定向内积](../../continuity/winding.md#热迹和压强)，字符二点的四次幂至多为倍荷字符二点。半径不超过一，故条件值也满足该式。用 Jensen 得 $C_q^4\le C_{2q}$。按[各荷正首向量](../../continuity/charge-face.md)，$C_q$ 沿柱长的负对数率为 $E_B(q)$，得 (3)。

因此只要 $\mathcal H_B(l)\le C$，就有 $l E_B(1)\ge c(C)>0$。否则任取固定 $J$，荷 $1,2,\ldots,2^J$ 中各二次幂的首态对热迹都能同时贡献接近一，与上界矛盾。再由[整数荷凸性](../../continuity/charge-face.md)得 $l E_B(q)\ge c(C)|q|$。

## 二　由体界回到热迹

(1) 的首两行由[平板 (1)](slab.md#结论)与[环带 (2)](row.md#结论)等价。假设这两行成立，取 $R=\lfloor l/16\rfloor$ 用[逐行比较 (1)](row.md#结论)，有 $t_n(B)\le CM/l^2$。由[接缝 (1)](junction.md#结论)，$\mathcal H_B(4r+2)\le8\pi t_{2r}(B)$，取 $4r+2\le n$ 的最大整数 $r$ 并用热迹递减，即得 (2) 首行。小尺寸用 $t_n\le\beta M/n$ 和固定步数热迹的 $O(M)$ 界吸收。

在时间接缝上放纯虚偏移，分子除以分母即绕数的矩母函数。给一整层加场至全固定，按[场腿比较](../../ising-ii/vector.md#对源强的-rayleigh-比较)和[端角上界 (2)](slab.md#一任意有限分量的端角上界)，对数至多 $F_{n,B}(a)\le t_n(B)(\cosh a-1)$。压强结论由[三方向依次加倍](../../continuity/heat-cost.md#一不需要控制绕数的热迹上界)，每一步每点损失至多 $C/L^3$，再沿二次幂求和。取 $n=l$，长宽比有界时用第一节得到所述能隙。

还有一项更强的尾界。令 $l$ 趋大且三边之比有界，对各 $q\ge1$，
$$
  \Pr(|W|\ge q)\le C\exp[-c\min(q^{3/2},l q)] .                     \tag{4}
$$
这由下节能量界及[绕数的热迹求和](../../continuity/heat-cost.md#二立方体中单个绕数事件)得到。事实上分子中每个本征值留一半步数取热迹，另一半用荷下界，分母至少一。多平面的总绝对绕数用[合并荷](../../continuity/charge-sum.md)或有限并界。

## 三　从小偏移到每一个荷

先取正方形。$0<|\mu|\le1/4$ 且 $|\mu|\ge1/L$ 时，取 $n=\lfloor1/|\mu|\rfloor$。由[平板 (2)、(4)](slab.md)和 (2) 首行，
$$
        g_{B_L}(\mu)
          \le (\cosh(n\mu)-1)\frac{t_n(B_L)}{n L^2}
          \le C|\mu|^3 .
$$
$|\mu|\le c_0/L$ 时由第一节 $E_L(q)\ge c_0 |q|/L$ 得增压为零。中间区间用 $1/L$ 处的界和单调性即可。长宽比有界的矩形用最短横边替换 $L$，证明相同。

以 $\mu$ 与 $q$ 同号，$|\mu|=\epsilon\min(1,\sqrt{|q|}/L)$，用 $E_L(q)\ge\mu q-L^2 g_{B_L}(\mu)$ 得 (1) 末行，$\epsilon$ 取足够小。反过来同样下界对 $\mu q-E_L(q)$ 取上确界即得截面一致三次界，再送 $L\to\infty$。正荷 $q$ 的边际能量介于 $E_L(q)/q$ 与 $(E_L(2q)-E_L(q))/q\le3E_L(q)/q$ 之间，得所述替换。

在 $\beta_{\rm ord}$ 或 $\beta_*$，(1) 还给[正场相关体积和四阶判据](../../continuity/density-energy.md#结论)。未证明临界点满足 (1)，也没有从单独的周期热迹界推出 (1)。
