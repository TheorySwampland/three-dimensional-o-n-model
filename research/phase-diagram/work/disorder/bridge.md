# 同一条圈上真键增量的对数比较

研究推导，待复核。有限 XY 图，取两张逐边有序的非负表 $J^0\le J^1$，允许通过同一额外顶点加外场。记 $C_h=\cos(\theta_i-\theta_j)$，$h=ij$。令
$$
             \Delta_h=\langle C_h\rangle_{J^1}
                                  -\langle C_h\rangle_{J^0}.
$$
给一条长度 $d$ 的简单圈，圈上每条边 $e$ 满足 $J_e^0\ge\lambda>0$，圈上每个顶点在 $J^1$ 的总入射强度至多 $B$。任意两条不同的圈边 $g,h$ 满足
$$
     \boxed{\qquad
        \Delta_h\le \left(\frac{C_B}{\min(1,\lambda)}\right)^{C d}
                         K\Delta_g+C_B e^{-c K\log K}
                   \qquad(K\ge2).
          \qquad}                                                    \tag{1}
$$
$K$ 取整数。特别固定 $d,\lambda,B$，当 $\Delta_g\downarrow0$，只需付 $O(\log(1/\Delta_g)/\log\log(1/\Delta_g))$ 的因子。相同估计还可将两次增量分别改成 $\operatorname{Cov}(F,C_h),\operatorname{Cov}(F,C_g)$，$F$ 为任意一项整数余弦荷。与[相邻频率传递](../thermal/frequency.md#两条路的传递)相比，(1) 要求被上估的 $h$ 是已有真键。

## 先对一条参数线段求平均

写 $l=\min(1,\lambda)$。在 $J^0,J^1$ 的线段上任取 $J$。下调 $h$ 至多 $l/2$ 后，仍有
$$
                 \operatorname{Cov}(C_g,C_h)\ge (l/C_B)^{C d}.
                                                                    \tag{2}
$$
确实[双角展开 (2)](../thermal/frequency.md#两条路的传递)乘配分平方的分子对边强有非负 Taylor 系数。可以把所有接触圈顶点而不在圈上的边先删去，配分比的平方至多损失 $e^{2Bd}$。剩下圈内只留 $g,h$ 以外的每条圈边各出现一次的项，两个正弦及其余余弦的 Haar 积分模为 $2^{1-d}$，由沿圈同向及反向的两种 Fourier 选择得到。圈的配分平方至多 $e^{2Bd}$，合并即得 (2)。

用[中点的条件比较 (1)](contact.md#允许全部中点强度时)，在 $h$ 上取 $t=l$、$b=l/2$。对任意整数余弦荷 $F$，结合 (2) 得
$$
       \operatorname{Cov}_{J}(F,C_g)
            \ge(l/C_B)^{Cd}\int_0^{l/2}
                     \operatorname{Cov}_{J-u\mathbf1_h}(F,C_h)\,du .
                                                                    \tag{3}
$$
取 $F$ 为各处的边余弦，对两张表之间的线段积分。用同一 $u$ 同时将两张表的 $h$ 边减去 $u$，记所得 $\Delta_h$ 为 $\Delta_h(u)$。不要求这条边在两张表中相等。于是
$$
                    \Delta_g\ge(l/C_B)^{Cd}\int_0^{l/2}\Delta_h(u)\,du .
                                                                    \tag{4}
$$

## 只在被下调的一条边上截断

把 $J_h^0$ 暂换成参数 $z$，把 $J_h^1$ 换成 $z+J_h^1-J_h^0$，其它边维持原值。记相应配分为 $Z_0(z),Z_1(z)$。令 $D(z)$ 为对应 $h$ 读数之差，置 $x=J_h^0$。函数
$$
                    A(z)=\frac{Z_0(z)Z_1(z)}{Z_0(x)Z_1(x)}D(z)
$$
是整个函数，关于 $z$ 的 Taylor 系数非负。事实上把两套角写成 $\alpha+\delta,\alpha-\delta$，保留 Haar 积分。每条边指数变为
$$
          (J_e^1+J_e^0)\cos\alpha_e\cos\delta_e
                -(J_e^1-J_e^0)\sin\alpha_e\sin\delta_e ,
$$
其中 $\alpha_e,\delta_e$ 是对应角差。测量插入为 $-2\sin\alpha_h\sin\delta_h$。展开后正弦对的总数（含测量）必须为偶数，两个角积分相同，故全是非负项。$z$ 仅进入一处余弦项。

对 $z$ 的 $k$ 阶系数，在原两份实积分直接把测量差及两个余弦之和的模取上界，得到
$$
                     0\le [z^k] A\le 2e^{2B}\, 2^k/k!.
$$
因此 $A(x)$ 中 $k>K$ 的尾部至多 $C_B e^{-c K\log K}$。而 $0\le u\le l/2$ 时 $\Delta_h(u)$ 至少为 $e^{-2B} A(x-u)$；对 $k\le K$，
$$
      \int_0^{l/2}(x-u)^k\,du
           =x^k\frac{x}{k+1}\left[1-(1-l/(2x))^{k+1}\right]
           \ge\frac{l x^k}{2(K+1)} .
$$
代入 (4)，再用 $A(x)=\Delta_h$，即得 (1)。对单独的协方差版本，直接从 (3) 开始，把 $A(z)$ 的分子换成该协方差乘配分平方。双角式中测量为两荷差的乘积，其模有一致上界，同一系数及尾部估计均适用。

## 便于与非真键合用的形式

仍用同一个简单圈，任取圈上的两点 $x,y$，不要求相邻，$g$ 仍是圈上的一条真键。用 $\Delta_{xy}$ 表示两张图的点积均值差。则
$$
     \boxed{\qquad
       \Delta_{xy}\le
              (C_B K/l)^{Cd}\left(\Delta_g+C_B e^{-c K\log K}\right),
                       \qquad l=\min(1,\lambda).
              \qquad}                                                \tag{5}
$$
也适用于两项单独协方差。此处付的次数因子是 $K$ 的 $O(d)$ 次幂，和[相邻频率比较 (1)](../thermal/frequency.md#两条路的传递)中的 $O(dK)$ 不同。

用[局部增强](../../../ising-to-o-n/work/xy-threshold/support.md#有限图局部增强)的思路。选圈上从 $x$ 到 $y$ 的一条简单路 $P$，长度 $m$。把两张表沿 $P$ 各键都增 $z\ge0$，写增后 $e\in P$ 的均值差为 $D_e(z)$。将它乘以两配分的积，归一化用 $z=0$ 的两配分积。所得幂级数关于两份同增的各键强度都有非负系数，仍是上一节的混合双角证明。

在 $0\le z\le l/K$，把每条路边的原来较小强度 $x_e$ 用 $x_e+z$ 代替。所有路边的总次数不超过 $K$ 的项至多乘 $(1+1/K)^K\le e$，配分积也不减。对高于 $K$ 次的尾项，在各边的共同增量变量都以零为基点时，只须对同一正实方向的参数求系数。即令路径上较小强度为 $y(x_e+z)$，较大强度保持两表的原差，取 $y$ 的 $k$ 次项，最后取 $y=1$。将 $m$ 个余弦和取模，得到相对于原配分积的上界 $2e^{2Bm}[2m(B+1)]^k/k!$。于是
$$
             D_e(z)\le e\,\Delta_e+C_B^d e^{-c K\log K}
                                                                    \tag{6}
$$
在 $K\ge C_B(m+1)^2$ 时成立。这里 $e$ 在乘号前表示自然对数底数。

为使 (5) 在全部 $K$ 上成立，也可直接按每条边**分别**截断。此时低次数部分总代价最多 $e^m$。对某一条边次数超过 $K$ 的部分，只将这条边的较小强度置为 $y(x_e+z)$，余边保持在 $z$ 增量处，逐系数取上界 $2e^{2B+2m}[2(B+1)]^k/k!$。对坏边求和，得到未加 $K$ 限制的
$$
            D_e(z)\le e^m\Delta_e+C_B^d e^{-cK\log K}.
$$
这里在每条固定边上只读另一条表与它的非负强度差，因而余边的指数可直接用真实配分控制。

置 $t=l/K$。对 $0\le z\le t$ 的 $\sum_{e\in P}D_e(z)$ 积分，即为两图中 $\langle\exp(t\sum_{e\in P}C_e)\rangle$ 的对数差。每个指数均值至多 $e^{mt}$，所以其直接差也至多是所积上界的 $e^{mt}$ 倍。另一方面，按余弦字符展开，所有项的差都非负，保留沿路每条边一次的一项，其系数至少 $(t/2)^m$，得到直接差至少为 $(t/2)^m\Delta_{xy}$。代入 (1) 并用 $m\le d$ 即得 (5)。对协方差版本，用同一张图，积分的是加到 $P$ 上以后 $\langle F\rangle$ 的导数，得到 $\operatorname{Cov}(F,\exp(t\sum C_e))$ 除以指数均值。相同的低高次数分拆及单项提取适用。
