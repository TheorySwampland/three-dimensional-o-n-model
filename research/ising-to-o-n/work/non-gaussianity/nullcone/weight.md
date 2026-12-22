# 无需二荷取等的真空圈局部二次估计

**研究推导，待复核。** 使用[逐配对上界](diagram.md)和[连续无色表](../coloring/limit.md)。假设 W、可积纪录、牛顿核、零场及 $N\ge3$。本页及下页**不要求** $K_0=K-2\alpha^2G^2$ 消失。用[局部平方](../coloring/square.md)定义的 $B_r$，包括其中的 $1/\alpha$。把核写成
$$
 \begin{aligned}
   k_r(z)&=\frac r{2\alpha C_\eta}(\eta_r*\eta_r)(z),
                     \qquad 0\le k_r(z)\le C r^{-2}
                                      \mathbf1_{\{|z|\le C r\}},\\
   F_{\gamma,r}(x)&=(k_r*L_\gamma)(x),\qquad
                           \int G(z) k_r(z)\,dz=\frac1{2\alpha}.
 \end{aligned}
$$
$v$ 是 $B_r$ 中的固定光滑紧支实窗。以下 $0<r\le1$，$K_*$ 为任一固定紧盒。取有限测度
$$
           d\lambda_*=\mathbb P(d\omega)
               \sum_\gamma L_\gamma(K_*)\,\mathbf1_{K_*}(x)L_\gamma(dx)
                                                       \delta_\gamma ,
$$
其中 $\omega$ 只保留无色表，最后一项表示记住圈的编号。$K_*$ 可取一列递增的穷竭盒。

## 单圈和异圈

有 $C_*<\infty$，对任意整数 $p\ge1$，
$$
  \boxed{\quad \int F_{\gamma,r}(x)^p\,d\lambda_*
                             \le C_*^{p+1}(p!)^2 .\quad}                \tag{1}
$$
同时
$$
 \begin{aligned}
     \mathbb E\sum_{\gamma\ne\lambda}
                  |B_r(L_\gamma,L_\lambda)|^2
                                 &\le C_v r,                         \tag{2}\\
      \int \left(\sum_{\lambda\ne\gamma}
                         F_{\lambda,r}(x)^2\right)^2d\lambda_*
                                 &\le C_* .                          \tag{3}
 \end{aligned}
$$
(3) 也允许用 $C r^{-2}\mathbf1_{\{|z|\le C r\}}$ 替代 $k_r$。

为证 (1)，按[给每圈指定标记](../coloring/limit.md#给定颜色)，在同圈取 $x,y$ 和 $p$ 枚邻近 $x$ 的标记。按循环次序求和。每个固定次序读一份指定配对乘 $N/2$，且 $p+2\ge3$。[逐图上界 (1)](diagram.md#指定配对)使任一份密度至多为其牛顿边乘积的 $C^{p+1}p!$ 倍，用 $(2p+3)!!\le C^{p+1}p!$ 即可。对每份先积分 $y\in K_*$，它的两条牛顿边按 Cauchy 在紧盒内只付常数，因为其余位置都限在固定的稍大盒内。余下的链有 $p$ 条边，每个新点在 $B(x,Cr)$ 内，按树从叶往 $x$ 积分，每条边至多付 $C'r^2$，正好抵掉 $k_r$ 的上界。最后加 $(p+1)!$ 个循环次序即给 (1)。两个阶乘仍足以控制非负变量平方根的指数矩。

在 (2) 取不同两枚圈各两次时间，四点密度由各自两点的 $G^2$ 之积乘常数上控。对两个平滑中心 $x,y$ 分别做四个位置积分，得到
$$
                  C_v r^2\int_{|z|\le C_v}(r+|z|)^{-4} dz=O_v(r).
$$
在 (3) 把平方展开，除 $\gamma$ 外的圈或者有一枚取四次时间，或者有两枚各取两次。$\gamma$ 的两点 $x,y$ 仍以 $G^2$ 上控。对其它圈各次序，全部四点在 $B(x,Cr)$ 中，按 $r$ 缩放，体积 $r^{12}$，四条边 $r^{-4}$，与四个局部核的 $r^{-8}$ 相消。缩放后的每个圈积分都是有限的，由牛顿核的局部平方可积或 Hilbert–Schmidt 范数即得。至此 (3) 也成立。

## 随点的权

取任意无色表可测函数 $w_\gamma(x)$，要求它在每个 $\lambda_*$ 下有各阶有限矩。则
$$
     \mathbb E\sum_{\gamma\ne\lambda}
              |B_r(w_\gamma L_\gamma,L_\lambda)|^2\to0 .            \tag{4}
$$
对有界权由 (2) 直接得到。取 $K_*$ 包住所有用到的位置并有余量，对截断余项 $w'$ 使用
$$
 \begin{aligned}
     &\mathbb E\sum_{\gamma\ne\lambda}
           |B_r(w'_\gamma L_\gamma,L_\lambda)|^2\\
     &\qquad\le C_v\int |w'_\gamma(x)|^2
                  \sum_{\lambda\ne\gamma}F_{\lambda,r}(x)^2
                                                         d\lambda_* .
 \end{aligned}
$$
确实将 $v$ 用一致上界控制，平滑中心积分给 $k_r$，再对 $L_\gamma(dx)$ 作 Cauchy。由 (3) 右边可对 $r$ 一致压小。

同圈部分可把 $v$ 从平滑中心移到第一输入点，得到
$$
      \mathbb E\sum_\gamma
       \left|B_r(w_\gamma L_\gamma,L_\gamma)
                 -\int v w_\gamma F_{\gamma,r}\,dL_\gamma\right|^2
                \le C_v r^2\int |w_\gamma|^2 F_{\gamma,r}^2
                                                d\lambda_* =O(r^2).
                                                                    \tag{5}
$$
这里只用 $v$ 的 Lipschitz 界和 (1)。若 $w_\gamma$ 自身在固定 $r$ 下需要平滑，积分均是按有限测度理解，无须先取 $w_\gamma$ 的光滑版本。

## 选取共同极限

从任一趋零的半径列取子列，再取各尾部的确定性有限凸组合。可使相应的 $F_{\gamma,r}$ 组合在每个 $\lambda_*$ 下各有限阶范数都收敛，记极限为 $F_\gamma(x)\ge0$。确实先在各 $L^2(\lambda_*)$ 中弱收敛，嵌套盒上的极限相容。由 Hilbert 空间中弱收敛列的各尾凸包闭包含有极限，可依次在前 $j$ 个盒上将误差压到 $1/j$。高阶用 (1) 和插值。特别
$$
             \int e^{c_*\sqrt{F_\gamma(x)}}d\lambda_*<\infty         \tag{6}
$$
对某个 $c_*>0$ 成立。局部零集的选择不影响按 $L_\gamma$ 求和的量。

以 $\mathcal B_j$ 表 $B_r$ 的同一批凸组合。则 (4) 对 $\mathcal B_j$ 成立，而由 (5) 和收敛性，
$$
       \mathbb E\sum_\gamma
            |\mathcal B_j(w_\gamma L_\gamma,L_\gamma)
                      -L_\gamma(v w_\gamma F_\gamma)|^2\to0 .       \tag{7}
$$
这里选择的凸组合与 $w,v$ 无关。$K_0=0$ 时已有[单尺度的更强界](../coloring/square.md)，结合 (7) 取 $w=1$，即有 $F_\gamma=1$ 于各圈占用几乎处处。一般时下页从这一份 $F_\gamma$ 中[选择取值一的部分](projection.md)。
