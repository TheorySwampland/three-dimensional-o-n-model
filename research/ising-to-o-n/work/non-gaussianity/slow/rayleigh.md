# 一访映射不总增大二次型之比

**有限图推导，待复核。** 沿用[一访映射](rigid.md)的 $V,B_i,B_v,T_v$。即使在两点树上，沿 $T_v$ 的方向，一访在普通磁方差中的占比也会严格下降。这没有否定[树图的本征值比较](tree.md)。

## 导数

取 $A_i=2B_i$、$A_v=\sum_i v_i A_i$、$T=2T_v$。于是
$$
       V(f,Tf)=A_v(f,f),\qquad
       \frac d{du}\frac{A_v(f+uTf,f+uTf)}{V(f+uTf,f+uTf)}
                             \bigg|_{u=0}
           =\frac{2A_v(f,f)^2}{V(f,f)^2}
              \left(\frac{V(f,f) A_v(f,Tf)}{A_v(f,f)^2}-1\right).
$$
取两个单位 XY 自旋，唯一边强度一。写
$$
     I_k=\sum_{j\ge0}\frac1{2^{2j+k}j!(j+k)!},
              \qquad g=I_1/I_0,\qquad r=I_2/I_0 .
$$
展开 $\exp(\cos\theta)$ 的 Fourier 系数即得
$$
         V=\begin{pmatrix}1&g\\g&1\end{pmatrix},\quad
         A_1=\begin{pmatrix}1&g\\g&r\end{pmatrix},\quad
         A_2=\begin{pmatrix}r&g\\g&1\end{pmatrix}.
$$
取 $f=(1,t),v=(1,s)$，其中 $t=1/4,\ s=9/20$。令
$$
 \begin{gathered}
        p=1+gt,\quad q=g+t,\quad x=1+2gt+rt^2,\quad y=r+2gt+t^2,\\
        d=x/p,\qquad e=sy/q,\qquad W=pd+(g+rt)e+s[(r+gt)d+qe].
 \end{gathered}
$$
于是 $Tf=(d,e)$，$A_v(f,Tf)=W$。代入可得
$$
              -0.00037< \frac{(p+tq) W}{(x+sy)^2}-1<-0.00036 .
$$
各 $I_k$ 可取 $j=0,\ldots,11$ 的有理和作下端，另加 $10^{-20}$ 作上端。尾部首项后各项比至多 $1/(4\cdot13^2)$。按正数区间四则运算，每个商的下界取分子的下端除分母的上端，上界反过来，即得上述两端。故沿这枚非线性映射走任意充分小的正步就会下降。把走完的窗再乘任意正常数不影响结论。

## 寻找例子

[小图搜索](rayleigh.py)使用等分圆周求积，冻结一枚全局角。固定边强及窗 $f$ 后，以 $y_i=v_i A_i(f,f)/A_v(f,f)$ 为单纯形变量，导数括号内的商为 $\sum_{ij} y_i y_j V(f,f) A_i(f,\delta_j)/(A_i(f,f)V(j,f))$。数值中对称化这一矩阵并迭代重配 $y_i$，只作筛选。上面的两点例子使用独立的有理区间计算。
