# 固定真空时一份秩一增边上的任意多条同端桥

**研究推导，待复核。** [共同方向的矩阵比较](ray.md)给出一次削弱。在同一份秩一增边上，保留真空不变，还可连续改变开路强度，在任意强度保留全部同端桥的单侧对数凹性。特别地，对一处格点时间加势后，还能在同一点继续加势。

## 有限图和桥

取有限图，单位球面自旋 $s_i\in\mathbb R^N$，$N\ge2$。底图作用为非负铁磁边 $\sum_{i<j}J_{ij}s_i\cdot s_j$，另允许实场 $\sum_i h_i\cdot s_i$。固定维数 $2\le d\le N$ 的颜色空间 $E$，要求 $h_i\perp E$。记 $\alpha=d/2$，令 $z_i=s_i^1+\mathrm i s_i^2$ 用 $E$ 中两根正交轴。给定非负列 $u$ 和 $x>0$，在底图作用中添加
$$
              x\left|\sum_i u_i \operatorname{proj}_E s_i\right|^2 .
$$
用 $Z_x$ 表全配分，期望用 $\langle\cdot\rangle_x$。主要情形为 $d=N$、零场，此时增加的非自边强度为 $2x u_i u_j$。如[临界块剂量](../onset/block.md#一块上的有限图结论)，用非负窗时这是 [Qiu 注 7.3](https://arxiv.org/pdf/2612.26587v1#page=31) 所用的一类倾斜，固定倾斜后的磁矩上界可用 [D’Ambrosio 推论 1.4(b)](https://hexagonmath.org/pdf/2612.05780v1#page=2)。本页需要改变开放桥的步权，同时保持全部真空项，所以下面使用两列荷源。

在 $0\le y\le x$，读若干条指定配对的普通桥，步列允许重复地点。按[绝对时间密度 (4)](../traceaxis/active.md#普通链的绝对时间)，底图每步权 $J_{ij}/2$，**新增步**用 $y u_i u_j$，包括 $i=j$。每次停留各有一份 Lebesgue 微元，含终点。$T_i$ 为全部桥在 $i$ 的停留总和，$q_i=1-T_i$。乘上
$$
     \mathbf1_{\{q>0\}}\frac{Z_x(q)}{Z_x(\mathbf1)}
                          \prod_i q_i^{N/2-1}.
$$
$Z_x(q)$ 的所有自旋乘实际半径 $\sqrt{q_i}$，包括外场及全部新增作用，仍用 $x$。底图没有自步。关于新增自步和常数项的区别见[标记路径的约定](../replica/empty.md)。

记 $K_y$ 为单桥核，$C_k(w_1,\ldots,w_k)$ 为 $k$ 条桥分别从 $w_j$ 到 $u$ 的质量，省略 $x,y$。端窗按多线性求和，$C_0=1$。当 $y=x$ 时，配对展开给
$$
      K_x(i,j)=\langle z_i\bar z_j\rangle_x,\qquad
      C_k(w_1,\ldots,w_k)=\frac1{k!}
                  \left\langle \prod_j z_{w_j}\,\bar z_u^k\right\rangle_x .
$$
同号两端不能相接，全部负端权相同。若 $d<N$，沿标记桥的颜色在 $E$ 内，外场腿不接入标记桥。未标记部分仍按 $N$ 个分量求和。

## 结论

对任意 $k\ge0$、非负 $w_1,\ldots,w_k$ 及任意实窗 $f$，有
$$
 \boxed{\qquad
     C_k(\mathbf w)\,C_{k+2}(\mathbf w,f,f)
                     \le C_{k+1}(\mathbf w,f)^2 .
       \qquad}                                                      \tag{1}
$$
这把[原图的一访矩阵](../traceaxis/active.md#一访的矩阵)推广到同一开路强度下的全部同端桥，允许强度与真空不同。更一般地，
$$
       p\ \longmapsto\
       \sum_{l\ge0} \frac{C_{k+l}(\mathbf w,p,\ldots,p)}{l!}          \tag{2}
$$
在 $p\ge0$ 上为对数凹或恒零，$p$ 重复 $l$ 次。当 $y=x$ 时这是底图增边后固定负源的荷配分导数。在其它强度并不假设 (2) 仍是普通自旋模型的配分。

单桥上标出一条新增步并切开，得
$$
      \frac{d}{dy}K_y(f,f)=C_2(f,f).
$$
确实切口前后两端分别乘 $u_i,u_j$，后段倒读。自步也有两份停留，按原次序接回无重数。由于有限图上绝对时间积分在步数上有阶乘分母，可在有界强度区间内逐项微分。由 (1) 取 $k=0$ 得
$$
   \boxed{\qquad K'_y\preceq K_y u u^\top K_y,\qquad
      K_a\succeq (K_b^{-1}+(b-a)uu^\top)^{-1}
                       \quad(0\le a\le b\le x).\qquad}             \tag{3}
$$
先在 $K_y$ 正定的区间取逆积分得第二式。$K_x$ 正定由满支撑，第二式又使最小特征值在向下延拓时有正下界，故区间覆盖全部强度。

取 $d=N$、$u=e_i$ 为一枚点。新增自作用在单位球面上为常数，未读配分比给 $e^{-xT_i}$。允许全部新增自步，每次原停留长度 $l$ 在 $m$ 个自步处细分给 $l^m/m!$，合计补回 $e^{yT_i}$。因此 $K_y=V_{(x-y)e_i}$。在 (1)、(2) 中同样是在原来的全部真实桥上乘 $e^{-(x-y)T_i}$。这证明在第一处剂量以后仍可在同一处作 (3) 的比较。[逐点反例](leaf.md#逐点迭代不能推广)中加势的点有改变。

## 底图上的一个正源

仅用底图，设
$$
    M_k(r,b)=\left.
      \partial_{w_1}\cdots\partial_{w_k}
              \left\langle e^{z_p+\bar z_u}\right\rangle_0
                                  \right|_{p=ru+b},\qquad r>0 .
$$
先取 $u,w_j$ 严格正，以后用连续性。则 $M=M_k(r,0)>0$，沿给定的实 $f$ 写
$$
  m=\partial_f\log M_k(r,0),\quad
  D=-\partial_f^2\log M_k(r,0),\quad H=-(\log M)'' ,
$$
其中 $\partial_f$ 只动 $b$，撇号只动 $r$。由[单侧荷源对数凹性](../../phase-diagram/charge.md)及[两列荷的稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，
$$
                    H,D\ge0,\qquad (m')^2\le HD .                   \tag{4}
$$
这里只在 $b=0$ 取 Hessian，$f$ 无需非负。底图的固定实场在所用平面的正交补内。

对 $0<y\le x$，定义
$$
 \begin{aligned}
     \delta&=1/y-1/x,\qquad A_0(r)=r^{\alpha-1},\\
     A_j(r)&=\frac{1}{(j-1)!}
            \int_0^r t^{j-1}e^{-\delta t}(r-t)^{\alpha-1}\,dt
                                                        \quad(j\ge1).
 \end{aligned}
$$
则有共同积分式
$$
 \boxed{\qquad
      C_j(\mathbf w)=\frac{Z_0}{Z_x\Gamma(\alpha)x^\alpha y^j}
              \int_0^\infty e^{-r/x} A_j(r) M_j(r,0)\,dr .
       \qquad}                                                      \tag{5}
$$
$M_j$ 使用 $j$ 根相应的起端。这些积分绝对收敛，因为平面荷平衡允许把 $ru,u$ 改为 $\sqrt r\,u,\sqrt r\,u$，固定阶导数只多出幂因子，原点用解析性。

核对 (5)。先在任意正平方半径表 $q$ 上计算，将各边作用、外场和磁腿都带实际半径，等式两边乘 $Z_x(q)\prod_i q_i^{N/2-1}$，对 $q$ 作 Laplace 变换。参数 $\sigma_i$ 充分大。记
$$
   R=(\operatorname{diag}\sigma-J/2)^{-1},\qquad a=u^\top R u .
$$
底图真空的变换记为 $Z_*$。带 $x$ 的真空变换为 $Z_*(1-xa)^{-\alpha}$，由逐点极坐标还原实高斯积分即得，因为 $d$ 个增边分量中没有实场。按[步列的径向变换](../onset/slot.md#一套高斯槽同时读两份二点)，一条从 $w_i$ 到 $u$ 的开路额外给出
$$
      w_i^\top(\operatorname{diag}\sigma-J/2-yuu^\top)^{-1}u
                     =\frac{w_i^\top R u}{1-ya}.
$$
另一方面底图带 $M_j(r,0)$ 的真空变换为 $Z_*e^{ra}\prod_i w_i^\top R u$，仍由高斯积分得到。$e^{-r/x} A_j(r)/(\Gamma(\alpha)x^\alpha y^j)$ 恰为两份独立 Gamma 变量之和的密度，形状分别为 $\alpha,j$，尺度分别为 $x,y$，$j=0$ 时第二份恒为零。故积分 $e^{ra}$ 正好给出 $(1-xa)^{-\alpha}(1-ya)^{-j}$。按正项展开可交换积分，由变换唯一性及正半径上的连续性得到 (5)，实测试再按多线性处理。

## 相邻三份权的恒等式

令
$$
     d\omega=e^{-r/x}A_{k+2}(r)M(r)\,dr,\quad
     \lambda=A_{k+1}/A_{k+2},\quad W=-\log(d\omega/dr).
$$
有
$$
   \boxed{\quad
     W''=H-\lambda',\qquad -\lambda'\ge0,\qquad
     \lambda^2+\lambda'=A_k/A_{k+2}>0 .
     \quad}                                                         \tag{6}
$$
第一、三项用 $A_{i+1}'=A_i-\delta A_{i+1}$。对第二项，$(k+1)/\lambda$ 是 $t$ 在密度正比于 $t^k e^{-\delta t}(r-t)^{\alpha-1}$、$0<t<r$ 下的均值。增大 $r$ 时新旧密度之比在原区间上不减，另有右侧新增区间，故均值不减。

用[带两份权的方差比较](../schur/soft.md#带两份权的方差比较)的分部积分法，(4)、(6) 给出
$$
        \int(m^2-D)d\omega\le
            \frac{(\int\lambda m\,d\omega)^2}
                 {\int(\lambda^2+\lambda')d\omega}.               \tag{7}
$$
具体地，先把积分限制在正半轴内部的闭区间，取
$b=\int m\,d\omega/\int\lambda\,d\omega$，解 $v'-W'v=m-b\lambda$，两端取零。由选择 $b$ 可解。分部积分得
$$
 \begin{aligned}
    \int m^2 d\omega
       &=\int [(v')^2+H v^2-\lambda'(v+b)^2
                                   +b^2(\lambda^2+\lambda')]d\omega,\\
    \int m^2 d\omega
       &=-\int m'v\,d\omega + b\int \lambda m\,d\omega .
 \end{aligned}
$$
对第二行用 (4) 和两项的 Cauchy，再用第一行，即得
$$
 \int m^2d\omega
   \le\left(\int m^2 d\omega\right)^{1/2}
     \left(\int D\,d\omega+
        \frac{(\int\lambda m\,d\omega)^2}
              {\int(\lambda^2+\lambda')d\omega}\right)^{1/2}.
$$
这证明了截断版本。放开截断时，$M(m^2-D)$ 和 $M m$ 都是 (5) 所需的普通导数，故可直接传递 (7)。以 (5) 代入 (7) 就是 (1)。$y=0$ 及非负边界方向均由连续性得到。

## 从零点传至非负源

为使 (2) 的含义明确，以下给出初等齐次化。固定前 $k$ 根窗，正整数 $n\ge2$，置
$$
      P_n(s,p)=\sum_{j=0}^n\binom nj\, s^{n-j}
                            C_{k+j}(\mathbf w,p,\ldots,p)/n^j .
$$
仍设全部 $w_i,u$ 逐点严格正。由零步桥可知每个系数严格为正。任取 $n-2$ 个坐标导数，其中 $l$ 个是 $p$ 坐标，对应点列记为 $\mathbf a$。所得二次型是常正因子乘
$$
      s^2 C_{k+l}(\mathbf w,\mathbf a)
       +\frac{2s}{n} C_{k+l+1}(\mathbf w,\mathbf a,p)
       +\frac1{n^2} C_{k+l+2}(\mathbf w,\mathbf a,p,p).
$$
由 (1) 恰有一个正特征值。

对剩余次数递推。若 $Q$ 是任一剩余次数 $l\ge3$ 的坐标导数，$A=\nabla^2 Q$、$A_i=\nabla^2\partial_iQ$ 都在同一个严格正点 $a$ 计算。由归纳，$A_i$ 只有一个正特征值，因此 $A_i\preceq A_i a a^\top A_i/(a^\top A_i a)$。以 $a_i/(l-2)$ 加权求和并用齐次性，得到
$$
     A\preceq A D A,\qquad D=\operatorname{diag}(a_i/(Aa)_i).
$$
矩阵 $D^{1/2}A D^{1/2}$ 逐项严格正，$D^{-1/2}a$ 是特征值一的严格正向量。由 Perron 定理其余特征值均小于一，而上述不等式使它们都非正。递推至 $P_n$ 本身，即有 $\nabla^2\log P_n\preceq0$，只需再次对 $a$ 用同样的单正方向界和齐次性。

令 $s=1$，再送 $n\to\infty$。按逐项正性将 $y$ 放至 $x$，在 $j$ 条非负端窗上有 $C_j\le\|u\|_1^j\prod_{l=1}^j\|w_l\|_1/j!$。因此极限正是 (2)，有界集上一致收敛。对数凹不等式传至极限及非负边界。

本页只在每条新增步及全部指定桥的一端共享 $u$ 时使用这套三权恒等式。若真空与开路的差来自多个重叠方向，(5) 尚无对应的一元积分式。
