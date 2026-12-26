# 由一次正抛物线搬动得到全部连续次二次切口的对偶

**研究推导，待复核。** 在[物理 Lorentz 网](../armmotion/boost.md)上沿用[平面和光面对偶](notch.md)的坐标。记
$$
    A(f)=\mathcal F(\Gamma_+(f)),\qquad
    B(f)=\mathcal F(\Gamma_-(f)).
$$
本页证明
$$
       \boxed{\qquad
              A(f)'=B(f)
              \quad\text{若 } f\in C(\mathbb R),\,
                       |f(x)|=o(1+x^2)\ (|x|\to\infty).
          \qquad}                                                   \tag{1}
$$
同时任意有界连续剖面产生光面平移，在全部背景上精确地加上该剖面。这是 [Ising 光面剖面结论](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Wedge/Profile.lean#L49)在同一物理网中的实现。以下直接用真开区域代数，无须先认定截锥代数等于所有外楔的交。

## 仿射剖面和半侧模群

约定 $U\cdot D=UDU^*$，反酉时同样。称剖面 $f$ 可用，若它有常数下界及一份正二次首项的抛物线上界。所用 $A(f)$ 有循环分离真空，因为它含一只开双锥且在一只楔内。令
$$
 V_f(t)=\Delta_{A(f)}^{it/(2\pi)},\qquad s_t=1-e^{-t}.
$$
$V_0(t)$ 使 $(q,x,v)$ 变为 $(e^t q,x,e^{-t}v)$。对仿射函数 $l(x)=d+b x$，下列 Poincaré 变换给酉群 $U_l(s)$，
$$
       (q,x,v)\longmapsto
       \left(q,\ x-\frac{sbq}{2},\,
                    v+sd+sbx-\frac{s^2b^2 q}4\right).
$$
这些群彼此交换，并满足
$$
   U_l(s)\cdot A(f)=A(f+sl),\quad
   V_l(t)=U_l(s_t)V_0(t),\quad
   V_l(t)\cdot A(f)=A(l+e^{-t}(f-l)).
                                                                    \tag{2}
$$
第一式在 $q>0$ 上直接把 $v+(x-y)^2/q$ 变为原式加 $sl(y)$。其余各式由模协变和群律。这里仿射函数可没有常数下界。所有变换固定真空。

对可用 $f$，存在唯一强连续酉群 $U_f$ 使
$$
  V_f(t)=U_f(s_t)V_0(t),\qquad
  V_0(t)U_f(s)V_0(-t)=U_f(e^{-t}s),\qquad
  A(f)=U_f(1)\cdot A(0).                                             \tag{3}
$$
先设 $f\ge0$。由 (2) 及 $A$ 反单调，$V_0(t)\cdot A(f)\subset A(f)$ 于 $t\le0$，用[半侧模包含公式](../energy/horizon.md#标准模作用)的负时间版本得 (3)，且 $U_f(s)=e^{isP_f}$，$P_f\ge0$。一般若 $k\le f$ 为常数，$f-k\ge0$。对 $f-k$ 的模群中要先确认它的 $U_{f-k}$ 与竖直平移交换。为此对任意非负可用 $g$ 和任意仿射下界 $l\le g$，再以 $A(l)$ 为基准，用同一半侧模包含得一群 $W$ 满足
$$
             V_g(t)=W(s_t)V_l(t),\qquad
             U_g(s_t)=W(s_t)U_l(s_t).
$$
第二式在零附近成立。若三个酉群满足这样的逐参数乘积关系，将两个足够小的参数相加比较，即知两因子群的任意小参数互相交换，故任意实参数也交换，等式在全轴成立。取 $l=-1$ 即得竖直平移的交换。于是以 $U_k(1)$ 共轭 $A(f-k)$ 的模群，(3) 成立且 $U_f(s)=U_{f-k}(s)U_k(s)$。$s_t$ 覆盖零附近给唯一性。由 (3) 还得 $U_{\lambda f}(s)=U_f(\lambda s)$ 对 $\lambda>0$ 成立。

记 $J$ 为 $A(0)$ 的模共轭。其[几何反射](../armmotion/boost.md#正确的群律)将 $(q,x,v)$ 变为 $(-q,x,-v)$，故
$$
                B(f)=J\cdot A(-f),\qquad
                    J U_g(s) J=U_g(-s)
                                                                    \tag{4}
$$
第二式对可用 $g$ 成立。非负时由正生成元及 $U_g(s)\cdot A(0)\subset A(0)$ 对 $s\ge0$ 用[Borchers 关系](../action/horizon.md#取交与取并)，一般时再用竖直平移。

## 先只加正二次首项的抛物线

设 $p(x)=x^2$。其每个仿射函数减一个充分大常数都是它的下界，故 $U_p$ 与全部 $U_l$ 交换。由 (2)、(3) 对 $a>0$，
$$
                U_{ap+l}(s)=U_p(as)U_l(s).
$$
特别地，任两份正二次首项的抛物线 $r,h$ 有
$$
              U_r(1)\cdot A(h)=A(r+h).
$$
对每个可用 $f$ 都有
$$
                \boxed{\qquad U_r(1)\cdot A(f)=A(f+r).\qquad}       \tag{5}
$$
以下是[抛物线共终性](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Wedge/Transport.lean#L18)的直接证明。对任意剖面 $g$，
$$
                  A(g)=\bigvee_{h\ge g} A(h)
                                                                    \tag{6}
$$
其中只取正二次首项的抛物线。对 $(q,x,v)\in\Gamma_+(g)$，可先稍增 $q$ 为 $q+\epsilon$ 且稍减 $v$ 为 $v-\epsilon$，仍属于该开集。取 $h(y)=v-\epsilon+(x-y)^2/(q+\epsilon)$，有 $h\ge g$，且原点在 $\Gamma_+(h)$。后一项的严格内部性由差有严格正的最低值且二次首项为正得出。用开覆盖可加性得 (6)。若 $g=f+r$，因 $f$ 有常数下界，$1/(q+\epsilon)$ 至少是 $r$ 的二次系数；再稍减 $\epsilon$ 可取严格大于。于是 $h-r$ 也为正二次首项的抛物线，故 (6) 中可只取 $h=r+h_0$，其中 $h_0\ge f$。按抛物线两两相加的结论即得 (5)。

凡有可用 $f,g$ 满足 $U_f(1)\cdot A(g)=A(f+g)$，就有
$$
        U_{f+g}(s)=U_f(s)U_g(s),\qquad
               [U_f(s),U_g(t)]=0\quad(s,t\in\mathbb R).             \tag{7}
$$
对两侧取模群得
$$
        U_{f+g}(s)=U_f(1)U_g(s)U_f(-1)\,U_f(s)
                \qquad(s=s_t).
$$
用第一节的三个群乘积论证，再撤去 $U_f(1)$ 的共轭即得 (7)。应用于 (5)，可用 $f$ 的群和每一份抛物线群交换。故 $U_f(1)\cdot A(r)=A(f+r)$，再对任意 $g$ 用 (6)，得
$$
                    U_f(1)\cdot A(g)\subset A(f+g).
                                                                    \tag{8}
$$
此处未对一般剖面假定可加性。

## 正负搬动与二次夹逼

若 $f$ 有界，且 $A(f)'=B(f)$，由 (3)、(4) 可知
$$
           A(-f)=U_f(-1)\cdot A(0),
             \qquad U_{-f}(s)=U_f(-s).
$$
第二式由第一式取模群并用 (3) 得到。因此以 $-f$ 对 $f+g$ 再用 (8)，得
$$
             U_f(1)\cdot A(g)=A(f+g)
                             \qquad(g\text{ 任意}).
                                                                    \tag{9}
$$
反向也成立。若有界 $f$ 满足 (9)，取 $g=-f$ 得上段第一式，按 (4) 取回即为对偶。

由[紧支非负折线的光面对偶 (3)](notch.md#推到光面)，这些折线满足 (9)，其负号也满足。两份具有 (9) 的有界剖面的和仍有 (9)，用 (7) 即可。因此每份实值紧支有限折线 $h$ 都满足 (9) 及 $A(h)'=B(h)$，只须分别用正部、负部。

任取 (1) 的 $f$ 及 $\epsilon>0$。可取一份实值紧支有限折线 $h$，满足
$$
         |h(x)-f(x)|\le r(x):=\epsilon(1+x^2).
$$
例如先在足够远处用连续截断乘子取掉尾部，再对紧支连续函数作折线一致逼近。下面是[两份小抛物线](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Wedge/Envelope.lean#L25)的比较，
$$
 \begin{aligned}
       U_r(1)\cdot A(h)=A(h+r)&\subset A(f),\\
                  U_r(-1)\cdot A(f)'&\subset A(h)'=B(h),\\
        U_r(-1)\cdot B(h)=J\cdot A(-h+r)&\subset B(f).
 \end{aligned}
$$
所以 $U_r(-2)\cdot A(f)'\subset B(f)$。但 $U_r(-2)=U_p(-2\epsilon)U_1(-2\epsilon)$ 强趋于恒等，因而 $A(f)'\subset B(f)$。反向用两开区域的严格类空性和局域性，证得 (1)。两次 (5) 只用于有界的 $\pm h$，不需要 $f$ 本身有常数下界。

## 任意背景上的平移

尤其当 $f$ 有界连续时，(1) 和 (9) 给
$$
         U_f(s)\cdot A(g)=A(g+sf),\qquad
         U_f(s)\cdot B(g)=B(g+sf) \qquad(s\in\mathbb R).              \tag{10}
$$
正 $s$ 用正伸缩，负 $s$ 用 $-f$，第二式用 (4)。这两个代数公式允许任意实值背景 $g$。另对每个可用 $g$，(7) 给出交换及相加公式。特别光面测试不再依赖某个剖面有全程一致的有限斜率上界。

(1) 和 (10) 均在同一物理空间上得到。此处未断言正二次首项的抛物线自身具有对偶，也未先把整个物理空间认作磁空间。
