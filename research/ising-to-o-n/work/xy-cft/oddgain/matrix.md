# 两枚标记在每个固定自旋的高层配对

**研究推导，待复核。** 在[对称两对](paired.md)的固定共形聚点上，取维三全对称标量实空间 $E$，允许只在两色的带符号置换下不变。取实正交单位基 $A_i$。以下不要求维三三点为零。对实矩阵 $X$ 设
$$
 F_X(r,u)=(4r)^6\sum_{i,j,k,h}X_{ij}X_{kh}
      \langle A_i(-e) A_j(e) A_k(-r n) A_h(r n)\rangle ,
        \qquad u=e\cdot n,\qquad 0<r<1 .
$$
令
$$
 \begin{aligned}
     F_X(r,u)&=\sum_{\lambda,l} b_{\lambda,l}(X) r^\lambda P_l(u),\\
 B_l(X;r)&=\sum_\lambda b_{\lambda,l}(X) r^\lambda
       =\frac{2l+1}2\int_{-1}^1 F_X(r,u) P_l(u)\,du .
 \end{aligned}                                                       \tag{1}
$$
$b_{\lambda,l}$ 是非负二次型，因它是径向谱投影的范数平方。$l$ 偶时只用到 $X$ 的对称部分，$l$ 奇时只用到反对称部分。下文总取 $X^t=(-1)^l X$，$\|X\|$ 为 Hilbert–Schmidt 范数。

**结论。** 每个固定 $l$，按二次型有
$$
        \boxed{\quad
         \sum_{\lambda\le L}b_{\lambda,l}(X)
              =\left(\frac{(2l+1)4^6}{10\cdot10!}
                          +o(1)\right)L^{10}\|X\|^2 .
        \quad}                                                      \tag{2}
$$
所以对于任意固定 $c>1$，当 $L$ 足够大时，在 $L<\lambda\le cL$ 的每个固定偶自旋能分离整个 $\operatorname{Sym}^2 E$ 的双点标记，奇自旋能分离整个 $\bigwedge^2 E$。这里用的是带内**所有**能级的联合读数，未声称每个孤立能级都有这么大的重数。

特别，若有[两枚独立的驻定标记](../relative/family.md)，则 $AA,\ (AB+BA)/2,\ BB$ 在上述每个偶自旋窗口均为三个独立的双点投影，$AB-BA$ 在每个奇自旋窗口投影非零。在[驻定四点正负展开](sign.md)的两侧，分别只留任一允许自旋和任意高截线以上的谱权，都已给对称双标记的严格正定二次型。对 (3) 中的正侧取自旋零即可，负侧高带可取自旋二。由有限维极化及[指数尾界](sign.md#三个交比区域)，对称双标记上的级数绝对收敛。

## 两对分别碰撞时的恒等算子

写 $w=|e-r n|$。当 $r\uparrow1$、$u\uparrow1$，两端分别在 $-e,e$ 的固定小球中缩并。每对点先乘 $w^6$，真空项为内积，余项的径向范数为 $O(w^\delta)$，其中 $\delta>1$ 由[偶态下界](../stress/fusion.md#只假定共形子列时)给出。真空与任一侧的余项配对都为零，因为单份两点恰为内积乘 $w^{-6}$。两球的反射范数给有界配对，见[有缓冲的分离配对](../stress/radial.md#两个任意径向态的分离配对)和[有限带真代表](fixed.md#有限带在真球上的矩)。因此
$$
          F_X(r,u)=(4r)^6 w^{-12}
                      \{\|X\|^2+O(w^{2\delta}\|X\|^2)\}.           \tag{3}
$$
任取小的固定 $w_0$，$w\ge w_0,\ 0\le u\le1$ 上所有核一致有界。$u<0$ 端由交换两腿 $F_X(r,-u)=(-1)^l F_X(r,u)$ 取得。

令 $\eta=1-r$，则 $w^2=\eta^2+2r(1-u)$，$|du|=w\,dw/r$。由 $P_l(1)=1$，(1)、(3) 给
$$
               \lim_{r\uparrow1}\eta^{10} B_l(X;r)
                         =\frac{(2l+1)4^6}{10}\,\|X\|^2 .          \tag{4}
$$
代 $r=\exp(-(k+1)/L)$，按 (1) 取 $[0,1]$ 上的正测度
$$
              \nu_L=L^{-10}\sum_\lambda b_{\lambda,l}(X)
                          e^{-\lambda/L}\,\delta_{e^{-\lambda/L}} .
$$
其 $k$ 次矩趋于 (4) 右边乘 $(k+1)^{-10}$，$k\ge0$。因多项式稠密，测度弱收敛到 (4) 右边乘 $|\log x|^9\,dx/9!$。用 $x^{-1}\mathbf1_{x\ge e^{-1}}$ 测试便得 (2)。固定场的矩阵空间有限维，对每个二次型极化即可同时得到范数误差。

## 首中性夹乘矩阵

这一节把 $E$ 限为全部内部 $O(2)$ 不变的维三标量。记[首中性标量](simple.md)为 $\varepsilon$，能量为 $d$，$H_{ik}=\mathcal C(A_i,A_k,\varepsilon)$。令
$$
     V_l(r)=(2l+1)(4r)^6\int_0^1 P_l(u)
                              (\eta^2+2r(1-u))^{-6}\,du .
$$
则
$$
 \boxed{\quad
       \lim_{r\uparrow1}\eta^{10-2d}
                      \{B_l(X;r)-V_l(r)\|X\|^2\}
        =\frac{(2l+1)4^6}{(10-2d)2^{2d}}
                            \operatorname{Tr}(X^t H X H).
       \quad}                                                       \tag{5}
$$
确实在 (3) 的每一对归一化后保留 $H_{ik} w^d\varepsilon(\pm e)$，余项在所在的固定小球为 $O(w^{d+\kappa})$，$\kappa>0$ 来自本场谱隙。真空和余项仍无贡献。两枚 $\varepsilon$ 的配对是 $2^{-2d}$，其余误差为 $O(w^{2d+\kappa})$。用 (4) 的同一积分即得 (5)。

令 $X=A\otimes A$，(5) 中的迹为 $\mathcal C(A,A,\varepsilon)^2$。令 $X=(A\otimes B-B\otimes A)/\sqrt2$，则为 $H(A,A)H(B,B)-H(A,B)^2$。因此任一固定偶自旋的高层生成函数次项可以确定整个首中性三点矩阵至共同符号。若两份实二次型平方相同，它们的差与和之积为零，多项式环无零因子。这里对次项使用的是指数权，减去真空配对后的系数没有逐能级正号，不能直接用 (2) 中的正测度步骤。
