# 同一外场方向上的迹协方差与秩一增边

## 一个保持定理

给定有限零场单位球面铁磁图，$N\ge4$。对任意非负向量 $a$ 记 $S_a=\sum_i a_i s_i$。固定非负 $w$，在原图上增添
$$
           r X_w+\frac{\lambda}{2}|S_w|^2,\qquad
           X_w=e\cdot S_w,\quad |e|=1,\quad r,\lambda\ge0 .
$$
取任意非负 $u,v$，记
$$
 T_{uv}(r,\lambda)=
 \langle S_u\cdot S_v\rangle-\langle S_u\rangle\cdot\langle S_v\rangle .
$$
这是向量协方差的迹。

**定理。** 如果 $T_{uv}(r,0)$ 在 $r\ge0$ 不增，则对任意 $\lambda\ge0$，$T_{uv}(r,\lambda)$ 也在 $r\ge0$ 不增。假设和结论只针对同一对 $u,v$。特别是在增边后的零外场图上，
$$
 \boxed{\quad
       N\operatorname{Cov}(S_u\cdot S_v,|S_w|^2)
                  \le 2\langle S_u\cdot S_w\rangle
                         \langle S_v\cdot S_w\rangle .
       \quad}                                                        \tag{1}
$$
后者对 $T_{uv}$ 在 $r=0$ 求二阶导数并利用整体旋转即可。此处不对其它点对或纵向均值假设单调性。

## 同向场的 Stieltjes 形式

先固定增边图，即固定 $\lambda$，令 $x=r^2$，记
$$
             \langle e\cdot S_u\rangle=r f_u(x).
$$
由[任意分量的球面 Lee–Yang 定理](../../continuity/cone-source.md)，$f_u$ 在非负实轴是以下函数连同其任意固定阶导数的局部一致极限：
$$
             \sum_k\frac{a_k}{x+\rho_k},\qquad
                    a_k\ge0,\quad \rho_k>0 .
$$
事实上用该文的保持共同旋转的多项式逼近，沿同轴场 $r w$，配分是 $r$ 的偶多项式。令 $r=-\mathrm i t$，所得多项式在实 $t$ 上实根且在零点不为零。在 $t w$ 上额外沿 $u$ 的导数除以多项式，是上半平面虚部非正的有理函数，因两个方向都非负，按额外方向的各根逐一取对数导数即可。先取 $w$ 各分量严格正，沿额外方向求导使总次数至少降一，分母在 $t$ 上达到原多项式总次数，故没有多项式部分。其实极点均一阶，剩数非负；由奇性，把 $\pm\sqrt{\rho_k}$ 两极点合并后换回实场，正得到上面的形式。配分及矩的紧一致收敛给出取极限，场方向有零项时再将 $w+\epsilon\mathbf1$ 代回并令 $\epsilon\downarrow0$。

因此对 $x\ge0$，
$$
 f_u\ge0,\qquad f_u'\le0,\qquad
 -x f_u'\le f_u,\qquad 0\le x f_u''\le-2 f_u'.
$$
置 $h_u=f_u+2x f_u'$，即纵向均值对 $r$ 的导数。于是
$$
               |h_u|\le f_u,\qquad |h_u'|\le -3 f_u'.                \tag{2}
$$
关于 $x$ 的导数在 $x=0$ 取右导数。并未使用 $h_u\ge0$。

这里有一个初值类：在任意图上，$T_{uw}(r,0)$ 在 $r$ 上不增。因为它等于 $h_u+(N-1)f_u$，导数由 (2) 得到。事实上直接逐个分式看，此条对 $N\ge2$ 也成立。

## 径向热方程

用[沿场增边的热方程](../../switch/ray.md#热方程)并对协方差矩阵取迹。为明确右端，令外场为一般 $y\cdot S_w$，$Z$ 为配分，则 $\partial_\lambda Z=\Delta_y Z/2$。对 $\log Z$ 的方程沿 $u,v$ 的两个额外向量场求混合导数，收缩相同分量，得到
$$
 (\partial_\lambda-\tfrac12\Delta_y
                 -\nabla_y\log Z\cdot\nabla_y)T_{uv}
       =\operatorname{tr}\big[(\nabla_y\langle S_u\rangle)
                                (\nabla_y\langle S_v\rangle)^\top\big] .
$$
$\langle S_u\rangle=f_u(|y|^2)y$，故用 $x=|y|^2$ 后，
$$
  \partial_\lambda T_{uv}
    = 2x T_{uv}''+(N+2x f_w)T_{uv}'+P,\qquad
              P=h_u h_v+(N-1)f_u f_v .
$$
而 (2) 给
$$
               P'\le(N-4)(f_u'f_v+f_u f_v')\le0 .
$$
这正是取迹及使用锥管实根性的地方。故 $D=-T_{uv}'$ 满足
$$
 \partial_\lambda D\ge
  2x D''+(N+2+2x f_w)D'+(2 f_w+2x f_w')D .                          \tag{3}
$$
初值按假设非负。有限图上各磁矩有界，$D$ 有界，且 $f_w,x f_w'$ 在任意有限 $\lambda$ 区间一致有界，可由 (2) 及零点附近有界性得到。在 (3) 左边减去右边的算子下，$\epsilon e^{C\lambda}(1+x)$ 对充分大 $C$ 严格为正。把它加到 $D$，在无穷远排除了首次零点。若在 $x=0$ 首次为零，二阶项系数为零，一阶系数严格正，右导数非负，也与严格微分不等式矛盾。内部情形同理。令 $\epsilon\downarrow0$，得 $D\ge0$，证毕。

## 多层任意内图

从互不相交的任意有限铁磁图开始，每一张给定一个端口 $S_{w_i}$，内部不要求任何两键符号。选取若干张合并，以非负系数合成 $S_w=\sum_i b_i S_{w_i}$，并增加 $\lambda |S_w|^2/2$ 的作用。把 $S_w$ 当作新图的端口，继续合并任意有限层。每层内部必须保留新增的自作用。最后总端口记为 $S_W$。

若 $u,v$ 分别支在不同起始图上，则在整张图上 $T_{uv}(r,0)$ 对场 $r X_W$ 不增，并且有
$$
           N\operatorname{Cov}(S_u\cdot S_v, |S_W|^2)
                   \le 2\langle S_u\cdot S_W\rangle
                          \langle S_v\cdot S_W\rangle .
$$
事实上两张分支首次合并前，给定同向场时仍独立，迹协方差恒零。合并后由保持定理得到不增。其后再与其它分支不交并时，原分支上的 $r$ 只作非负常数缩放，再由定理保持。若两测试支在同一张起始图上，但其中一个就是该图的端口，则用上一节的初值类同样成立。对上述合法点对可按非负权求和。这里可以测量一张起始图中完全不在端口支撑上的自旋，与[辅助网络](attachment.md)中只测端口之和的情形不同。

此结论沿**同一**场方向传播。一般目标图的正耦合矩阵不能任意减去 $\lambda ww^{\mathsf T}$ 而仍保持铁磁，因此它尚未对任意图、任意不同窗口证明 (1)。
