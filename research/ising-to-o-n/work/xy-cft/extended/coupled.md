# 固定检测消去整簇同调方程的未知量

**研究推导，待复核。** 取[正驻定点的两向谱尾](tempered.md#两个方向的谱尾)及[一次响应](transit.md#反向的一步和固定检测柱)，记
$$
          B=B_t,\quad X=J_t^x,\quad
          {\cal D}_a=\mathscr D_{t,a},\qquad
          X a={\cal D}_a\mathbf F .
$$
$B$ 是三次窄带上的整胞矩阵，$X$ 是检测同构。这里另有一个任意的近单位矩阵 $A$ 作用于**检测坐标**。不需要它与 $B$ 相似。

## 一次相减后的方程

固定 $m\ge1$，以下 $V,D,r,R,S,\xi$ 是检测变量 $y$ 的 $m$ 次齐次多项式。$pV=0,\ D1=0$，$r$ 是检测坐标值。设
$$
 \begin{aligned}
       V(Ay)-\mathcal P V(y)+U_c X^{-1}r(y)&\equiv R(y),\\
       D(y)-D(Ay)\mathcal L
             -{\cal D}_{X^{-1}r(y)}\mathcal L
                         -\mathcal B_p(\cdot,V(y))&=S(y),\\
                           D(y)\mathbf F&=\xi(y).
 \end{aligned}                                                       \tag{1}
$$
$\equiv$ 只去掉常数和普通平移差，按[多线性预算](tempered.md#多线性乘积的预算)使用。势本身取 $B$ 对称，这里的对称指原来的有限内部群与立方群。可令 $pR=0$，于是第一行所余亦居中。假设各未知量在本次需要的较强范数有共同上盖，原函数只要求各所需范数有限，无共同大小要求。

用 $O_{\mathcal S}(e)$ 表任意预先指定的有限组势半范数为 $O(e)$，$O_{\mathcal S'}(e)$ 表对任意预定有限组 $u>1$，由 $C e|f|_{u,M}$ 控制，$M$ 可取足够大。多项式在单位输入上计。对任意固定 $0<e<1$ 有
$$
 \boxed{\quad
  \begin{gathered}
      R=O_{\mathcal S}(e),\quad S=O_{\mathcal S'}(e),\quad \xi=O(e)\\
          \Longrightarrow\quad
      V\equiv O_{\mathcal S}(e),\quad D=O_{\mathcal S'}(e),
                         \quad r=O(e).
  \end{gathered}
       \quad}                                                       \tag{2}
$$
即给定目标和 $m$，先指定充分多的较强有限输入要求，再要求 $B,A$ 充分近于单位。上盖不取决于 $e$ 及两矩阵的内部谱间距。$V\equiv O_{\mathcal S}(e)$ 表存在一份满足所列全部要求的同余代表。

## 消去横向和反向

写 $a(y)=J_c V(y)$。由[平移差消去](weak.md#消去普通平移差)，有
$$
          a(Ay)-B a(y)+X^{-1}r(y)=J_cR(y) .                        \tag{3}
$$
在严格低于窄带的非真空带，按[横向公式 (2)](homolog.md#在势投影坐标求解)第一行，以 $A$ 代替其中的 $B_t$，得 $J_<V=O(e)$。高带只迭代有限次。在 $A^{-1}y$ 代入 (1) 第一行，反复使用，记 $Q_>=1-UJ$，得
$$
    Q_>V(y)\equiv
        \mathcal P^l Q_>V(A^{-l}y)
         +\sum_{i=0}^{l-1}\mathcal P^i Q_>R(A^{-i-1}y).
$$
因为每一份居中平移差全在高带且传后仍为平移差。取 $l=\lceil C\log(e^{-1})\rceil+1$，使末项之外的初始数据贡献在[谱尾 (1)](tempered.md#两个方向的谱尾)下为 $O_{\mathcal S}(e)$，并使 $\|A^{-1}\|^m$ 小于衰减率倒数的平方根。源项也只付 $O_{\mathcal S}(e)$。只需对各原函数经整块重排后作一次终端预测，故迭代长度不增加所需矩和层权。得到
$$
               V\equiv U_c a+V_\perp,\qquad
                                  V_\perp=O_{\mathcal S}(e).
$$
这一步保留有限平移差，不取它们的闭包。

置 $D_0=D-{\cal D}_a$。将[响应恒等式 (3)](transit.md#反向的一步和固定检测柱)
$$
          \mathcal B_p(f,U_c a)={\cal D}_a f-{\cal D}_{B a}\mathcal L f
$$
代入 (1) 第二行，用 (3)，得
$$
       D_0(y)-D_0(Ay)\mathcal L
           =S(y)+\mathcal B_p(\cdot,V_\perp(y))
                             +{\cal D}_{J_cR(y)}\mathcal L .        \tag{4}
$$
右端为 $O_{\mathcal S'}(e)$，对任意指定的测试矩可先取 $V_\perp$ 的矩足够高。$D_0$ 杀常数，对 (4) 用[反向级数 (3)](homolog.md#在势投影坐标求解)的同一证明，$\|A\|^m$ 足够接近一便有 $D_0=O_{\mathcal S'}(e)$。第三行遂给 $a=X^{-1}(\xi-D_0\mathbf F)=O(e)$，再用 (3) 得 $r=O(e)$，即 (2)。

因此近单位的同次方程不必对 $a(Ay)-B a(y)$ 求逆。即使检测坐标中出现谱值乘积恰等于另一份谱值，所用横向和反向级数也都保留严格收缩。
