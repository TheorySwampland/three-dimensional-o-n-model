# 删去真实格点的一颗星时可同时增强余边

研究推导，待复核。对[单星不等式](mean.md#真实星和任意外界)给出一个严格余量。它只用于真实向量场，给每一项留下的邻点同时增加相接的剩余边强。不要求相接其它点的自旋同向。

## 删点和增键

固定 $N\ge2$ 及 $0<\beta_0\le\beta_1<\infty$。取有限三维最近邻铁磁图，边强在 $[\beta_0,\beta_1]$，可有固定外自旋。内点 $o$ 的邻点集 $B$ 也全部在内部，$o$ 无外场。写 $J_i=J_{oi}$，$c_{J_i}=B_N(J_i)-1$，这里 $B_N(r)=\int e^{r s^1}\,d\sigma(s)$。对 $D\subseteq B$，先删去 $\{o\}\cup D$，再把余下触及 $B\setminus D$ 的每条边强乘 $1+\delta$，包括相接外自旋的边。记所得配分为 $Z_D(\delta)$。则存在只依赖所列参数的 $\delta>0$，使
$$
          \boxed{\qquad
              Z\ge \sum_{D\subseteq B}
                         \left(\prod_{i\in D} c_{J_i}\right) Z_D(\delta).
                 \qquad}                                           \tag{1}
$$
同样可给非中心点任意有界实向量场，此时邻点上的场一并增强，$\delta$ 可依赖场上界。允许同时处理多个这样的星，只要任意两中心格距至少四，所有邻点之间均无直接边。

## 两个向量场的平均

以下写 $B=B_N$。对 $r,s\ge0$ 及固定单位向量 $e$，置
$$
       U(r,s)=\int\log B(|r u+s e|)\,d\sigma(u),\qquad
       V(r,s)=\log(B(r)+B(s)-1).
$$
当 $r+s\le R$ 时，
$$
      \boxed{\quad
         U(r,s)-V(r,s)
           \ge \frac{r^2s^2}{B(R)^2}
            \begin{cases}
             (r^2+s^2)/256,&N=2,\\[2pt]
             (N-2)/(4N^3),&N\ge3 .
            \end{cases}
             \quad}                                                \tag{2}
$$
取 $r=J_i$，给定星外所有自旋，令 $s$ 为邻点 $i$ 除中心边之外所受总向量场的模。$r$ 在正紧区间内，$s$ 在有界区间内。由 (2) 可取固定 $a>0$ 使
$$
            e^{U(r,s)}\ge B(s)+B(r)-1+a s^2.
$$
$B'(s)/s$ 在零点连续延拓且在紧区间有界，故右边至少是 $B((1+\delta)s)+B(r)-1$，其中 $\delta>0$ 充分小。此后如[单星证明](mean.md#真实星和任意外界)，保持外面自旋先对中心取几何平均，再将邻点的两项相乘并展开，即得 (1)。邻点之间无直接边使所有这些增强都按一份共同的新作用计算。

## 变换成一维波方程

记 $D_r=\partial_r^2+(N-1)r^{-1}\partial_r$。有 $D_r B=B$，例如对向量变量 $y$ 用 $\Delta_y e^{y\cdot u}=e^{y\cdot u}$ 再作球面平均。也有 $D_r U=D_s U$，因为 $U$ 是径向函数 $y\mapsto\log B(|y|)$ 在以 $s e$ 为中心、半径 $r$ 的球面上的平均。取 $s e$ 的 Laplace 或对半径取径向 Laplace 相等，由角向 Laplace 的积分为零即可。

置 $H(r)=B(r)^2-B'(r)^2-B(r)$。直接求导有
$$
      (D_r-D_s)V=\frac{H(r)-H(s)}{(B(r)+B(s)-1)^2},\qquad
      H'(r)=B'(r)\left(2(N-1)\frac{B'(r)}r-1\right).
$$
非负幂级数给 $B'(r)\ge r/N$，$N=2$ 时还有 $B'(r)\ge r/2+r^3/16$。因而 $N\ge3$ 时 $H'(r)\ge (N-2)r/N^2$，$N=2$ 时 $H'(r)\ge r^3/16$。

改用变量 $x=r^2+s^2$、$t=2rs$，$0\le t\le x$。令 $W=U-V$。这两个函数均光滑至 $t=0$，关于 $t$ 偶延拓。先在 $x>t$ 计算。因为
$$
        D_s-D_r=4(r^2-s^2)\mathscr D,\qquad
        \mathscr D=\partial_t^2+(N-1)t^{-1}\partial_t-\partial_x^2 ,
$$
且 $B(r)+B(s)-1\le B(r+s)$，在 $x+t\le R^2$ 有
$$
    \mathscr D W\ge B(R)^{-2}
             \begin{cases}
                x/256,& N=2,\\[2pt]
                (N-2)/(8N^2),&N\ge3 .
             \end{cases}
$$
在 $t=0$，$W$ 和 $\partial_t W$ 均为零。由 $\mathscr D(t^2)=2N$、$\mathscr D(xt^2)=2Nx$，对两行分别减去显式解，正好剩下证明 (2) 所需的零初值比较。在 $x=t$ 由连续性取极限。

## 零初值比较

取光滑 $w(x,t)$，在 $t=0$ 有零初值和零一阶时间导数，设 $\mathscr D w\ge0$。只在待测点 $x_0>t_0>0$ 的过去三角形
$$
                  0\le t\le t_0,\qquad |x-x_0|\le t_0-t
$$
上计算。若 $x_0+t_0\le R^2$，整块都在上述范围。

当 $N\ge3$，令 $b=(N-1)/2\ge1$，$v=t^b w$。有
$$
       v_{tt}-v_{xx}=t^b\mathscr D w + b(b-1)t^{-2}v .
$$
写 $L$ 为三角形中 $v^-/t^{b+2}$ 的上确界，有限性由初值给出。用一维波方程的零初值积分公式，右边负部至多给
$$
        v^-(x,t)\le b(b-1)L\int_0^t(t-s)s^b\,ds
                  =\frac{b(b-1)}{(b+1)(b+2)}L t^{b+2}.
$$
故 $L=0$。

当 $N=2$，对时间用
$$
       (Af)(x,t)=\int_0^t\frac{s f(x,s)}{\sqrt{t^2-s^2}}\,ds .
$$
本节 $A$ 只表示这项变换。代入 $s=t\sin\theta$ 后两次微分并对 $\theta$ 分部可得
$$
       (Aw)_{tt}-(Aw)_{xx}=A(\mathscr D w),\qquad
       A^2 w=\tfrac\pi2\int_0^t s w(x,s)\,ds .
$$
第一式中取差后被积式为 $-\partial_\theta[\sin\theta\cos\theta\,w_t(x,t\sin\theta)]$，第二式交换两个积分次序即可。$Aw$ 仍有零初值和零一阶时间导数，波方程右边非负，故 $Aw(x,t)$ 在每个固定 $x$ 处非负且随 $t$ 不减。于是 $A^2w(x,t)=t\int_0^{\pi/2}\sin\theta\,Aw(x,t\sin\theta)d\theta$ 也不减，给出 $w\ge0$。比较完成。

(1) 没有控制已使用任意多层、且各层之间有共同邻点时的全部根簇项。增强发生在留下的邻点周围，也不能直接据此比较改变全图温度后的磁化。
