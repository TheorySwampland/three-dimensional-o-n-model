# 两荷背景上的反号三荷与内外壳

**研究推导，待复核。** 三维零场自由 XY 在 $\beta_\chi$。用[三荷](../virial/third.md)的记号，$x=0,y=R e_1,P=x-y$，
$$
  g_s=G(se_1),\quad b_s=\sqrt{C(2x-2se_1)},\quad d_s=b_s/g_s,
  \qquad K=b_R^2,\quad k_3=C(3P),\quad
   \gamma_R^2=\frac{k_3 g_R}{K^2}.
$$
设有[超一次普通增长且无高斯磁子列](../pole/history.md#结论)，特别可取有非零磁场全格距极限的情形。以下距离用最大范数，$1\le s\le c_0R$，固定 $c_0$ 充分小。三荷轴值不要求固定倍率可比。

## 经另一端的一访

置
$$
 D(i,j)=\frac{C(2P+i-j)}K,\quad
 J(u)=D(x,u)=\frac{C(3x-u-2y)}K,\qquad
 I(u)=D(u,x)=\frac{C(x+u-2y)}K .
$$
$|u|\asymp s$ 时有
$$
 \boxed{\qquad
    \gamma_R^2 b_s\lesssim J(u)\lesssim b_s .
     \qquad}                                                       \tag{1}
$$
事实上在[背景开迹 (1)](../../switch/background.md#定理)上取 $2P$，考虑从 $x$ 到 $u$ 的开迹，只保留经过 $y$ 的部分，
$$
   J(u)\ \ge\ D(x,y)D(y,u)
       =\frac{k_3}{K^2}\,C(2x-y-u).
$$
由[无限臂的三角](../drift/cone.md#小锥和两端)，$H(u):=C(2x-y-u)\asymp g_R b_s$，因为 $t(u)\asymp d_s$，$t(y)\lesssim d_R\ll d_s$。这给下界。上界是[降阶 (2)](../winding/third.md#两侧各挪一枚标签)的 $J_2\le J_1$。同一证明只要 $s,R$ 两端合格且 $d_R/d_s$ 足够小。下界中 $\gamma_R$ 有平方，无额外的 $g_s$ 损失。

## 在一个壳上求和

下面取二进 $s,R$，写 $E_s=\{s\le |u|\le 2s\}$。同壳点 $u,v$ 有
$$
        D(u,v)\asymp G(u-v)+g_s .                                   \tag{2}
$$
上界用[六点交换 (2)](../pole/interval.md#四个窄团的相对误差)，
$$
           |g_R D(u,v)-C(x+u-y-v)|\le I(u) H(v).
$$
右边至多 $C g_s g_R$，用[裂腿上界 (3)](../pole/history.md#结论)的 $I(u)\lesssim 1/d_s$。四点用复 Wick。下界由[两图乘积](../../infrared/charged.md#证明) $D(u,v)D(v,u)\ge G(u-v)^2$ 和 $G(u-v)\gtrsim g_s$。同壳可任意固定倍加厚，相应减小 $c_0$。

以 $D(i,E_s)$ 或 $D(E_s,j)$ 表在该槽上均匀平均。对任意 $i,j$，
$$
 \boxed{\quad
  \inf_{u\in E_s}D(i,u)\gtrsim D(i,E_s),\qquad
  \inf_{u\in E_s}D(u,j)\gtrsim D(E_s,j),\qquad
  D(i,E_s)D(E_s,j)\lesssim g_s D(i,j).
  \quad}                                                           \tag{3}
$$
令 $A=\sum_{u\in E_s}D(i,u)$。以权 $1/D(u,j)$ 求和被访点，由[双访 (1)](../../switch/background.md#定理)和 Cauchy，
$$
     A^2\le 4D(i,j)
         \sum_{u,v\in E_s}\frac{D(i,u)D(u,v)}{D(u,j)}
       \lesssim D(i,j)\frac{|E_s|g_s A}{\inf_{u\in E_s}D(u,j)} .
$$
最后由 (2) 的行和界。取 $j\in E_s$ 时分母至少为 $c g_s$，消去 $A$ 得第一式。转置同证第二式，再用第二式于任意 $j$ 得末式。

由[单个远二荷下界 (1)](../pole/exponent.md#结论)，在 $Q_{3s}$ 上独立均匀取 $v,w$ 有 $\operatorname{av}C(v+w-2y)\gtrsim K/d_s$。这里用[任意远端方向的版本 (3)](../exact.md#先打开远端)。由[共同锚点三角 (3)](../pole/split.md#裂腿三角和短段)经 $x$ 得 $\operatorname{av}_{v\in Q_{3s}} I(v)\gtrsim1/d_s$。距离 $x$ 小于 $\epsilon s$ 的部分占至多 $C\epsilon^3/d_s$，因为 $d_s\lesssim d_{1\vee |v|}$。把 (3) 用在厚壳 $\epsilon s\le |v|\le 3s$，有
$$
                     I(u)\asymp 1/d_s\qquad (u\in E_s).             \tag{4}
$$
厚壳的常数只在固定 $\epsilon$ 后使用。$s$ 有界时可用[局部换位 (3)](../../embedding/energy.md#有界电荷的局部换位)。

## 两方向分开

取 $s\le c_1 t,\ t\le c_0 R$，固定 $c_1$ 充分小。对 $p\in E_s,u\in E_t$，
$$
 \begin{aligned}
       D(u,p)&\asymp b_s/d_t,\\
       c(b_t/d_s)\max\{g_t/g_s,J(u)/b_t\}
                  &\le D(p,u)\lesssim b_t/d_s .
 \end{aligned}                                                     \tag{5}
$$
第一行用同一六点交换的另一三角方向，
$$
        |g_R D(u,p)-I(u)H(p)|\le C(x+u-y-p).
$$
这是[四端方向数 (2)](../../switch/identity.md#四个外腿)把三种符号分配轮换，$I(u)H(p)\asymp g_R b_s/d_t$，剩余项按 Wick 至多 $C g_R g_s$，因 $d_t/d_s$ 小而可吸收。第二行上界是[三荷裂一腿 (1)](../virial/split.md#单点下界)，下界直接用 $D(p,u)\ge I(p)J(u)$ 以及 $D(p,u)D(u,p)\ge G(p-u)^2$。

设
$$
 \theta_s=\frac{D(x,E_s)}{b_s},\qquad
 \eta_s=\frac{d_sD(E_s,y)}{D(x,y)},\qquad
 A_{s,t}=\frac{d_s}{b_t}D(E_s,E_t),
$$
最后一个平均取独立壳。则
$$
 \boxed{\quad
 c\gamma_R^2\le\theta_t\lesssim\theta_s\lesssim 1,\qquad
 c\le\eta_s\lesssim\eta_t,\qquad
 \theta_s\eta_s\lesssim 1,\qquad
 A_{s,t}\lesssim \min\{\theta_t/\theta_s,\,\eta_s/\eta_t\}.
 \quad}                                                           \tag{6}
$$
确实 (3) 在从 $x$ 经 $E_t$ 到 $p$ 的方向给 $\theta_t b_t(b_s/d_t)\lesssim g_t J(p)$，故 $\theta_t\lesssim\theta_s$。从 $u$ 经 $E_s$ 到 $y$ 同理得 $\eta_s\lesssim\eta_t$。$\eta_s$ 下界用 $D(p,y)\ge I(p)D(x,y)$。余下三式分别从 $x$ 经 $E_s$ 到 $y$，从 $x$ 经 $E_s$ 到 $u$，从 $p$ 经 $E_t$ 到 $y$ 应用 (3)。两个半径在固定范围内可比时，(2)–(3) 的厚壳式给两方向的 $\theta,\eta$ 比较。特别 (6) 的 $\lesssim$ 常数不按中间壳数累乘。

对三荷边界再假设非零磁场全格距收敛且 $D_2=3/2$。由[三荷边界幂](../../embedding/association/third-boundary.md#结论)，沿一列二进 $R$ 有 $\gamma_R=R^{-o(1)}$，转至二进可用 $k_3$ 轴向单调和 $g,b$ 固定倍率可比。由 (6)，在 $R^{1/4}\le s\le R^{3/4}$ 取前缀最小 $\theta$ 和最大 $\eta$，各自与原值可比且其对数总变差为 $o(\log R)$。故可选长度趋于无穷的连续二进指标区间，使各自的值在整个区间内可比。此处未得到 $\theta_s\eta_s$ 的常数下界，也未从 (6) 反向控制 $A_{s,t}$。
