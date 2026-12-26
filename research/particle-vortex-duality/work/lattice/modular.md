# 两侧磁通给出的全部模谱

**研究推导，待复核。** 使用[实时间短距极限](algebra.md)。以下给出比排除正规迹态更强的结论，关键是同时在边界内外近似同一个向量，并对伴随取得任意给定的正比率。

## 适用的代数

坐标取 $(t,x,y)$。在原点的两侧各取一只开楔
$$
          W_\pm(a)=\{(t,x,y):\ \pm x>a|t|\},\qquad 0<a<\infty .
$$
设 $M$ 是全点词空间上的 von Neumann 代数，满足下列局部条件。每个固定支于 $W_+(a)$ 的实张量测试缩小充分多后，其[法向磁通酉算子](algebra.md#结论) $W_r$ 属于 $M$。每个固定支于 $W_-(a)$ 的相应算子缩小充分多后属于 $M'$。所需 $r$ 的上界允许依赖测试，也可先平移中心或交换空间坐标。

例如用[已知局域锥](causal.md#结论)取 $a\ge1/c_0$，$M=\mathfrak A(W_+(a))$ 即可。也可取有界开区
$$
             O=\{(t,x,y):a|t|+\max(|x-R|,|y|)<R\},
                    \qquad R>0 ,
$$
因其位于右楔内且在原点附近包含每个充分缩小的右楔紧集。以下均不需要 $M$ 的真空循环性。

对任何非零投影 $p\in M$、$pMp$ 上任何忠实正规态 $\varphi$，在其循环表示中有
$$
                 \boxed{\qquad
                  \operatorname{spec}\Delta_\varphi=[0,\infty).
                      \qquad}                                     \tag{1}
$$
所以 $M$ 为 III 型。若 $M$ 还是因子，则是 $\mathrm{III}_1$ 型。这里使用[中心值迹](https://users.math.msu.edu/users/banelson/conferences/GOALS/notes/vNa_notes.pdf#page=85)和 [III 型因子的 Connes 谱分类](https://www.math.uni-hamburg.de/home/wockel/teaching/data/SeminarFunkAnaWS2011/vonNeumannAlgebras.pdf#page=105)。确实若 $p$ 有限，则在其角代数上取中心值迹并合成忠实正规中心态，可分性保证后者存在。这时模算子恒等，与 (1) 矛盾。已知 III 型后，在因子情形取所有忠实正规态模谱的交，便给 $\mathrm{III}_1$。没有由单独一个向量的模谱作分类。

## 在短距核中制备两个半轴

对复张量测试及其有限和 $F$，置
$$
     k(F)(p)= c_e\sqrt{|p|/2}\int
          e^{it|p|-i(xp_1+yp_2)}F(t,x,y)\,dt\,dx\,dy
$$
在 $L^2(d^2p/(2\pi)^2)$ 内。对实测试其内积即[短距核 $K$](algebra.md#结论)。给定 $\lambda>0$，存在右、左楔中的一列复测试 $F_+,F_-$，沿此列
$$
 \|k(F_+)\|\to1,\qquad
 \|k(F_+)-k(F_-)\|+
           \|k(\bar F_+)-\lambda k(\bar F_-)\|\to0 .
\tag{2}
$$
以下先在 $k$ 内取极限，此处的参数均是短距缩放**之前**的形状参数。

令 $\tau=-(\log\lambda)/(2\pi)$，取实光滑紧支 $\chi$，在零附近等于一。定义
$$
       u_D(x)=\mathbf1_{x>0} x^{1+i\tau}(\chi(x/D)-\chi(x)),
                         \qquad D\to\infty .
$$
取非零实 $h\in C_c^\infty(\mathbb R)$。先用
$$
 F_\pm=(-\partial_t+\partial_x)
       \left[\delta_0(t)\,u_D(\pm x)L^{-1/2}h(y/L)\right],
\tag{3}
$$
稍后另乘常数。$\delta_0$ 只是记号。固定 $L,D$ 后，可在原楔内换成充分窄的实 Gevrey 近似单位，$k$ 中由空间 Fourier 快降及支配收敛即可逼近，伴随也相同。


在 Fourier 变换中，导数给 $i(|p|+p_1)$。固定 $D$ 令 $L\to\infty$，横向因子模方积分集中于 $p_2=0$，全部内积都只剩 $s=p_1>0$ 上的
$$
           \widehat u_D(\pm s)
        \quad\text{及}\quad
           \widehat{\bar u_D}(\pm s),\qquad
          \text{测度为 } C_h s^3\,ds,\quad C_h>0 .
$$
令 $\nu=2+i\tau$。在 $1/D<s<1$，
$$
        \widehat u_D(\pm s)
             =\Gamma(\nu)e^{\mp i\pi\nu/2}s^{-\nu}
                             +O(1+D^2(Ds)^{-4}).
\tag{4}
$$
确实全半轴 $x^{\nu-1}$ 的 Fourier 变换先乘 $e^{-\epsilon x}$ 计算再令 $\epsilon\downarrow0$。与 $\chi(x)$ 截断所得变换之差在 $s\ge1$ 为 $O(s^{-4})$，因 $(1-\chi(x))\mathbf1_{x>0}x^{\nu-1}$ 的四阶导数可积。在两种尺度上相减即得 (4)。$s>1$ 时两份主项相消，只余 $O(s^{-4})$，$s<1/D$ 时直接取 $O(D^2)$。所以 (4) 的主项限在该区间后，全部误差在 $L^2(s^3\,ds)$ 中为 $O(1)$，而主项范数为正的常数倍 $\sqrt{\log D}$。右、左主项之比为 $e^{\pi\tau}$，共轭测试的相应比为 $e^{-\pi\tau}$。将左侧测试再乘 $e^{\pi\tau}$，两份同除右侧的主项范数，便得 (2)。以上各次逼近逐个选取有限参数即可。

## 从两侧测试到任意角代数

把 $\varphi$ 通过 $X\mapsto pXp$ 延至 $M$。正规正泛函可写成可数个向量泛函之和，故在 $\mathcal H\otimes\ell^2$ 上由单位向量 $\xi$ 实现，$p\xi=\xi$。以下算子一律张量恒等。在 $\mathcal K=\overline{pMp\xi}$ 内 $\xi$ 是循环、分离向量。

有一列 $A\in M$ 和 $B\in M'$，使
$$
     \|A\xi\|\to1,\quad
     \|(A-B)\xi\|\to0,\quad
     \|(A^*-\lambda B^*)\xi\|\to0 .
\tag{5}
$$
具体对 (2) 的一组固定测试写 $F_\pm=\sum_j z_j a_j$，其中各 $a_j$ 为实张量，分别支于各自的楔。将它们替换为
$$
                 \sum_j z_j\frac{W_r(s a_j)-I}{is}.
$$
先固定 $s\ne0$，取 $r$ 充分小，此式在所需代数内。由[短距酉乘积 (1)](algebra.md#结论)的弱极限，任意两份差商作用于 $\xi$ 的内积在先 $r\downarrow0$、再 $s\downarrow0$ 后等于对应 $k(F)$ 的内积，取伴随则换成 $k(\bar F)$。固定 $s$ 时所有算子一致有界，故弱极限传到可数放大。逐次选取参数证明 (5)，不需无界场作用在 $\xi$ 上。


记 $S$ 为 $\mathcal K$ 内 Tomita 算子，$S=J\Delta_\varphi^{1/2}$，$S^*=J\Delta_\varphi^{-1/2}$。令 $x=pAp\xi$，$y=P_{\mathcal K} B\xi$。压缩后的 $B$ 在角代数的交换子内，故
$$
 Sx=pA^*p\xi,\qquad S^*y=P_{\mathcal K}B^*\xi .
$$
后一式也可直接在 $pMp\xi$ 上用交换关系验证。因 $B,B^*$ 均与 $p$ 交换，(5) 保留 $\|x\|\to1$、$\|x-y\|\to0$、$\|Sx-\lambda S^*y\|\to0$。于是
$$
  \left\|\frac{\Delta_\varphi-\lambda}{1+\Delta_\varphi}x\right\|
     \le \tfrac12\|Sx-\lambda S^*y\|+\lambda\|x-y\|\to0,
$$
这是在撤去 $J$ 后左乘 $\Delta_\varphi^{1/2}/(1+\Delta_\varphi)$。任意 $\lambda>0$ 都在谱内，由闭性补上零，证得 (1)。
