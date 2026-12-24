# 两步幂核的平方根界与四点交错图全次数正性

研究推导，待复核。证明[交错式的剩余比较](crossed.md#剩余比较)，包括任意有限整数 $N\ge3$。用[整数多项式程序](quartic.py)验证一个三阶矩阵恒等式和一个四次式的符号。系数检查的规模与分量数、图中各边的重数均无关。

## 结论

记 $S=x+y,\ A=x-y$，$x,y$ 是两份自旋的内积。卷积 $*$ 为两球面同时卷积，积分为两个内积的乘积先验。沿用[两步幂核](crossed.md)的
$$
 \begin{aligned}
    c&=N-2,\quad n=c+1,\qquad D=\mathcal L_y-\mathcal L_x,\\
    P&=S^a*S^r,\quad Q=S^b*S^s,\qquad
    Z=\int S P Q,\\
    X&=\int A (D P)Q,\quad Y=\int A P(D Q),\qquad
    L=n Z-X-Y .
 \end{aligned}
$$
$a,r$ 同奇偶，$b,s$ 同奇偶，两组奇偶相异，全部为非负整数。令 $p=\min(a,r), q=\min(b,s)$。则
$$
       \boxed{\qquad
            X,Y,L\ge0,\qquad
            L^2\le \frac{4pq}{(p+c)(q+c)} X Y .
                  \qquad}                                           \tag{1}
$$
$pq>0$ 时三个量都严格正，且平方比较严格。$N=2$ 时 $p q>0$ 的 (1) 是[圆周等号](crossed.md#剩余比较)，不使用下面的证明。

特别地，对 $r,s\ge1$，四点按照 $1,2,3,4$ 排列有
$$
       \boxed{\quad
        I=\mathbb E_0[A_{13} A_{24} S_{12}^{a} S_{23}^{b}
                                 S_{34}^{s-1} S_{41}^{r-1}]\ge0 .
           \quad}                                                    \tag{2}
$$
这是因为[交错式 (4)](crossed.md#四点交错的三个积分)给出
$$
              2rs I=\frac{s}{r+c}X+\frac r{s+c}Y-L .
$$
用算术几何平均及 $r\ge p,s\ge q$ 即得。符合上述奇偶形式时 $N\ge3$ 的 (2) 严格正，包括 $p q=0$，此时 $X,Y$ 有一个严格正，另一个与 $L$ 都为零。不合奇偶形式时 (2) 由逐点反号为零。

这里四条普通弧的次数可同时任意大，两个标记的对角线上都没有额外普通副本。也允许将任意弧的核换成 $S$ 的非负系数多项式及其一致极限，结论指 (2)。[一次边](corner.md)允许更一般的其它三弧。[原单元的物理四点定理](../../../ising-to-o-n/work/longitudinal-zero/four.md)也适用于实际两端图的替换，(2) 则单独处理求和前每组普通边次数。下文的新步骤是把升降后的谱权压到三个矩，再证明降低一条弧次数后的比较可以传回来。

## 三个谱矩

交换同组两数不改 $P$ 或 $Q$，交换两组只会交换 $X,Y$。故在证明 (1) 时总可设
$$
           a\le r,\qquad a<b\le s,\qquad
           m=(a+c,r+c,b+c+1,s+c+1),\qquad k=m_2,\quad l=m_3 ,
$$
下标从零开始。球谐次数用 $i,j\ge0$，令 $\lambda_i=i(i+c)$，$d_i$ 为球谐维数，$W_h(i,j)=\widehat{S^h}(i,j)$。记
$$
             u=i+j+c,\quad w=i-j,\qquad
             t=u^2+w^2,\quad v=u^2 w^2 .
$$
于是 $t-c^2=2(\lambda_i+\lambda_j)$，$v=(\lambda_i-\lambda_j)^2$。在如下非负有限权下取期望，
$$
                     d_i d_j\prod_{z\in m} W_{z-c}(i,j) .             \tag{3}
$$
乘积按重数。支撑为 $i+j\le a$，$i+j\equiv a\bmod 2$，见[幂核读数 (2)](jack.md#卷积的有限格点)。写 $\mathbf v=(1,\mathbb E t,\mathbb E v)^{\mathsf T}$。

用系数行 $e=(1,0,0), f=(0,1,0), g=(0,0,1)$。以下四行定义矩阵 $W$，取 $X_0,L_0,Y_0$ 依次为其三行，
$$
  \begin{aligned}
   Z_0 &= k(k-c)l(l-c)e+g+kl(f-c^2 e),\\
   X_0 &= (k+l)(k+l-c)g,\\
   Y_0 &= X_0+n Z_0-(k+l)[kl(f-c^2e)+2g],\\
   L_0 &= n Z_0-X_0-Y_0 .
  \end{aligned}                                                       \tag{4}
$$
则 $(X,L,Y)^{\mathsf T}$ 是 $W\mathbf v$ 的正常数倍。注意 $W$ 不读 $a,r$。

为证明，沿用[两步幂核的移位公式 (2)](crossed.md#两步幂核的降次)。把第一次数从 $i$ 移到 $i+\varepsilon$，$\varepsilon=\pm1$ 的概率分别是 $(i+c)/(2i+c), i/(2i+c)$。给定 $i,j$，记
$$
     U=\lambda_i-\lambda_j,\qquad R=(2i+c)\varepsilon-c.
$$
则 $R$ 的一、二、三次矩为 $0,4\lambda_i,-8c\lambda_i$，$U$ 升降后变成 $U+n+R$。把 $W_b(i+\varepsilon,j) W_s(i+\varepsilon,j)$ 写成 $W_{b+1}(i,j) W_{s+1}(i,j)$ 乘上移位系数，其分子为
$$
                     B=(k(k-c)+U-kR)(l(l-c)+U-lR).
$$
分母与次数无关。用 $S$ 或 $A$ 乘核时两坐标升降对有关积分的贡献相同。在 $X,Y$ 中 $A$ 的负号与 $D$ 交换坐标后的负号抵消。因此 $Z,X,Y$ 分别是 $B,UB,(U+n+R)B$ 的均值乘同一个正常数。交换 $i,j$ 后 $U$ 反号，$\mathbb E\lambda_i=\mathbb E(t-c^2)/4$，$\mathbb E\lambda_i U=\mathbb E v/2$。代入 $R$ 的三个矩即得 (4)。

## 降两次幂的封闭递推

写 $P_4,P_3,P_2,P_1$ 为 $m$ 的四至一次初等对称函数。置
$$
 \begin{aligned}
   K&=P_1-2c-1,\qquad H=K+c,\\
   B_0&=2P_4(c+1)+c^2(P_2-P_3)-2cP_3,\\
   B_1&=-P_3+(2c+1)P_2-c(c+2)P_1+c^2 .
 \end{aligned}
$$
$K,H$ 都严格正。下列三个恒等式仅用 (3)，
$$
 \begin{aligned}
  K\mathbb E t^2&=B_0+B_1\mathbb E t+2H\mathbb E v,\\
  K\mathbb E tv&=-P_4c^2+P_4\mathbb E t+(B_1+P_2-P_3)\mathbb E v,\\
  2H\mathbb E v^2&=P_4\mathbb E t^2-P_4 c^2\mathbb E t
                            -(P_3-P_2)\mathbb E tv-B_0\mathbb E v .
 \end{aligned}                                                        \tag{5}
$$

### 差分求和

在 $(u,w)$ 上作一步，改变一个坐标二个单位，另一个不动。改 $u$ 到 $u+2\delta$、$\delta=\pm1$ 时用系数
$$
       \frac{(u+\delta c)^2-w^2}{u^2-w^2}\prod_{z\in m}(z-\delta u).
                                                                         \tag{6}
$$
改 $w$ 时交换 $u,w$。沿每种步，出发权乘本步系数等于到达权乘反步系数。事实上，(3) 中每个 $W_{z-c}$ 正比于
$$
 \left[\prod_{q\in\{u,w\}}
          \Gamma(1+(z+q)/2)\Gamma(1+(z-q)/2)\right]^{-1}.
$$
这是[幂核读数](jack.md#卷积的有限格点)的另一个写法，允许出现半整数 Gamma。$u$ 增二时 $i,j$ 同增一，$w$ 增二时 $i$ 增一而 $j$ 减一。用 $d_{i+1}/d_i=(2i+c+2)(i+c)/[(2i+c)(i+1)]$ 和 Gamma 递推即得上述相等。离开支撑的系数为零。确实 $u\le m_0$，$u+w=2i+c,\ u-w=2j+c$，故在最外层或有一个次数为零时恰有相应零因子。

将 (6) 乘 $(1+\delta u)w^{2h}$，改 $w$ 的步也作对应交换。反步时这个因子变号，故对两种方向、两种坐标求和再取均值为零。记 $x=u^2,y=w^2$，定义
$$
 \begin{aligned}
   F(x)&=P_4+(P_2-P_3)x+(1-P_1)x^2,\\
   G(x)&=c^2 F(x)+2c x [P_4-P_3+(P_2-P_1)x+x^2].
 \end{aligned}
$$
对 $\delta$ 两值求和除以二得到
$$
    \mathbb E\left[y^h F(x)+x^h F(y)
                  +\frac{y^h G(x)-x^h G(y)}{x-y}\right]=0 .
$$
取 $h=0,1,2$，代入 $t=x+y,v=xy$ 就是 (5)。

### 传递矩阵

若 $a\ge2$，将 $a$ 降低二，$m_0$ 随之降低二。新的 (3) 正比于旧权乘
$$
                m_0^4-m_0^2 t+v=(m_0^2-u^2)(m_0^2-w^2),
$$
由上面的 Gamma 公式立得。用 $T$ 表示把
$$
           2HK\,\mathbb E[(m_0^4-m_0^2 t+v)(1,t,v)^{\mathsf T}]
$$
按 (5) 写成 $T\mathbf v$ 的矩阵。因此降低次数后的三项 $(X',L',Y')^{\mathsf T}$ 正比于 $W T\mathbf v$，比例严格正。

## 向上归纳的证书

对 $a\ge2,r\ge a,b\ge a+1,s\ge b,c\ge1$，有一个所有元严格正的实矩阵 $M$ 及正数 $h$ 使得
$$
                           M W T=h W .                                  \tag{7}
$$
定义
$$
                \Delta_a(u,v,w)=4ab uw-(a+c)(b+c)v^2 .
$$
以列向量为输入，$M$ 满足
$$
 \begin{aligned}
       &\Delta_a(M(0,0,1)^{\mathsf T})>0,\\
       &\Delta_a\left(M\begin{pmatrix}
                       (a-2)b\\2x(a-2)b\\x^2(a-2+c)(b+c)
                    \end{pmatrix}\right)>0
                        \qquad (a>2,\ x\ge0).
 \end{aligned}                                                         \tag{8}
$$

[程序](quartic.py)在本目录用下列命令运行。

~~~sh
uv run quartic.py
~~~

各项可按以下方法复现。

* 按 (4)、(5) 建立 $W,T$。先取 $WT\operatorname{adj} W$，除以全部元素的最大公因子，再取伴随阵并除一次最大公因子，得到 $M$。这里仅用此法找候选。程序的 inverse 函数用矩阵乘法直接核对 (7)，并检查 $h$ 及 $M$ 的每一项严格正。将 $a,r,b,s,c$ 依次写为 $2+A,2+A+R,3+A+B,3+A+B+S,1+C$，所有大写变量非负。上述严格正的检查只需展开后常数项严格正、全部系数非负。(8) 第一行也用这个检查。
* (8) 第二行左侧除以 $4ca^2(a+c)(b+c)(a+b+c+1)$，程序核对整除恒等式。代入上述非负变量后，商为一个关于 $x$ 至多四次、共 $12908$ 个单项式的多项式。先留出一个 $A^2$ 项，余式有 $327$ 项系数负。程序的 certificate 函数依次对每一项 $-d z^k$ 寻找两项 $u z^i,w z^j$，这里 $z$ 是全部六个非负变量，满足 $i+j=2k,\ 4uw\ge d^2$。三项和由均值不等式非负。扣去已用正系数后，最终检查余下系数逐项非负。所有次数、系数以及核对步骤只用整数或有理数。预留的 $A^2$ 在 $a>2$ 时严格正，得到 (8)。

## 初值和归纳

只须固定 $r,b,s$，把最小次数 $a$ 每次降二。

* $a=0$ 时 $P$ 为正常数，$X=L=0,\ Y=nZ>0$，例如 (3) 在 $(0,0)$ 集中，代入 (4) 即得。
* $a=1$ 时 (3) 只取 $(1,0),(0,1)$，有 $t=c^2+2n,v=n^2$。故 $X,L,Y$ 分别与
  $$
       n^2(b+s+c+2)(b+s+2c+2),\qquad
       2nbs(b+s+2c+2),\qquad
       nbs(b+c)(s+c)
  $$
  成同一个正比例。将这三项代入 $\Delta_1$，得到
  $$
              4c\,s(b+c)(b+c+2)(b+s+2c+2)b^2 n^3>0 .
  $$

在 $a\ge2$ 时，由 (7)，当前三项正比于 $M(X',L',Y')^{\mathsf T}$。$a=2$ 时直接用 (8) 第一行。$a>2$ 时，归纳假设给出 $X',Y'>0,\ L'\ge0,\ \Delta_{a-2}(X',L',Y')\ge0$。取 $x=L'/(2X')$，可把此列写成 (8) 第二行输入的正倍数，加第一行输入的非负倍数。两列经过 $M$ 后逐项严格正且 $\Delta_a>0$。这两个条件对正组合封闭，因为对称二阶矩阵
$$
              \begin{pmatrix}
                u & \tfrac12\sqrt{(a+c)(b+c)/(ab)}\,v\\
                \tfrac12\sqrt{(a+c)(b+c)/(ab)}\,v & w
              \end{pmatrix}
$$
正定的条件与 $u,w>0,\ \Delta_a>0$ 等价。于是 (1) 在全部次数上成立。
