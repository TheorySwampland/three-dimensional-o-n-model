# 压强条件下的普通振幅与二荷振幅

**研究推导，待复核。** 在周期立方体压强误差有界的条件下，用[递减磁振幅](../arrival/radial.md)把[零模的压强推论](mode.md)推进到普通振幅的 $2/3$ 次对数幂。三、四分量时二荷振幅对所有对数幂都有上界。这里没有证明周期压强误差假设，不要求磁场满足 Wick。

## 条件与结论

取三维最近邻零场铁磁球面，固定整数 $N\ge2$，在[偶周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$ 取平移不变态。记 $g_R=\langle z_0\bar z_{R e_1}\rangle$，$b_R=\sqrt{\langle z_0^2\bar z_{R e_1}^{\,2}\rangle}$，其中 $z=s^1+\mathrm i s^2$。假设存在 $C<\infty$ 使对任意二次幂 $L\ge4$ 有
$$
                    \log Z_{L,L,L}^{\rm phys}-L^3 p_\infty\le C .
$$
则
$$
 \boxed{\begin{aligned}
      R g_R &\lesssim (\log(2R))^{-2/3},\\
      R b_R &=o_B\big((\log(2R))^{-B}\big)
           \qquad\text{对 }N=3,4\text{ 及任意固定 }B>0 .
 \end{aligned}}                                                       \tag{1}
$$
第二行实际只需[齐次振幅响应](field.md#齐次响应)的 $\mathcal M(h)\lesssim\sqrt h$。第一行只需[普通压强](mode.md#齐次压强)的 $P_X(h)\lesssim |h|^{6/5}$。两种假设在 $h$ 充分小时成立即可。

## 普通振幅

沿用[递减磁振幅式 (1)–(2)](../arrival/radial.md#结论)的 $R_j=2^j,\ a_j=R_j g_{R_j},\ M_j,\ d_j$，其中 $d_j$ 是**未按真实方差定标**的大正磁窗四阶亏损。记
$$
             \nabla M_j=M_j-M_{j+1},\qquad m_j=\nabla M_j/M_j .
$$
该文给出
$$
         |a_j-c_\rho M_j|\lesssim M_j\sqrt{m_j},\qquad
               d_j\lesssim M_j^2 m_j,\qquad c_\rho>0 .
$$
由[普通压强的四阶推论](mode.md#单磁窗的四阶亏损)知 $d_j\gtrsim a_j^{7/2}$。若 $a_j\ge c_\rho M_j/2$，则 $\nabla M_j\gtrsim M_j^{5/2}$。否则由第一式 $\nabla M_j\gtrsim M_j$，因 $M_j$ 有界仍得到同一下界。因此
$$
           M_{j+1}^{-3/2}-M_j^{-3/2}
                            \ge \tfrac32 M_j^{-5/2}\nabla M_j\gtrsim1 .
$$
相加给出 (1) 首行的二进情形。一般整数 $R$ 只须把半径向下取整到二次幂，用轴值单调性。特别在任一坐标格面上
$$
        \sum_{x\in\mathbb Z^2}\langle z_0\bar z_{(0,x)}\rangle^2
                          \lesssim 1+\sum_{j\ge1} a_j^2<\infty ,
$$
因为按最大坐标反射可用轴值上控。

## 二荷纪录的分布

本节只使用 $a_j\lesssim1$，不用第一行的对数幂。设 $c_j=2^j b_{2^j}$。由同号比较 $c_j\lesssim a_j$。若第二行不成立，则固定某个 $B>0$，可取 $j\to\infty$ 使
$$
                                 c_j\gtrsim j^{-B} .
$$
先在二进半径说明，最后仍可按轴值单调性取整。固定 $\rho_0\in(3/2,3)$。对 $\rho>1$ 写
$$
          \mathcal B_i(\rho)
                       =\max_{0\le l\le i}2^{-(i-l)(\rho-1)}c_l .
$$
这与 $2^i \max_{1\le r\le2^i}(r/2^i)^\rho b_r$ 相差有界因子，由 $b$ 沿轴不增即可。

取 $t\le j$ 实现 $\mathcal B_j(\rho_0)$。则 $c_t\ge c_j$，$\mathcal B_t(\rho_0)=c_t$，且 $j-t\lesssim_B \log j$。对每个 $i\le t$，用[二荷纪录给出的相对比较](../twoplane/regular.md#结论)及[普通轴值的相对上界](../../continuity/prediction.md#结论)得到
$$
          \mathcal B_i(\rho_0)\gtrsim
                a_i\,\frac{c_t}{a_t}\gtrsim c_t\gtrsim j^{-B}.
                                                                    \tag{2}
$$
所以固定任意 $0<\eta<\rho_0-1$，更大的包络 $\mathcal B_i(1+\eta)$ 也有这一界。若 $u(i)$ 实现它，则
$$
       \mathcal B_{u(i)}(1+\eta)=c_{u(i)},\quad
        c_{u(i)}\gtrsim j^{-B},\quad
                           i-u(i)\lesssim_{\eta,B}\log j .
$$
因此在 $[j/2,t]$ 上至少有 $c_{\eta,B}j/\log j$ 个不同的 $1+\eta$ 二荷纪录满足 (2) 的振幅下界。取 $i$ 从 $2j/3$ 到 $t$ 即可，单个 $u(i)$ 只会覆盖 $O_{\eta,B}(\log j)$ 个 $i$。

## 在一份纪录上取小亏损

由于 $M_t\gtrsim a_t\gtrsim c_t\gtrsim j^{-B}$，有
$$
                    \sum_{i<t}m_i\le \log(M_0/M_t)\lesssim_B\log j .
$$
故上述纪录中有一个 $i<t$ 满足 $m_i\lesssim_{\eta,B}(\log j)^2/j$。在这个下标上 $a_i\gtrsim M_i$。按[大磁窗方差下界](mode.md#单磁窗的四阶亏损)，以 $R_i^{-5/2}$ 定标的单色磁窗方差至少为 $c M_i$。所以将同一窗改到方差一，[薄层场](plate.md#结论)使用的 $D_i$ 至多为 $C d_i/M_i^2\lesssim m_i$。这里可把 $d_i$ 的大实心盒本身作为开关磁窗，在一侧另取有固定比例空带的测量盒。

现在取任一 $B'>B$，一开始就将 $\eta$ 固定为[薄层比较 (6)](mode.md#与薄层场的比较)对该 $B'$ 所需的小常数。这份比较只用 $\mathcal M(h)\lesssim\sqrt h$。因为 $D_i\to0$，得到
$$
                  c_i=o(D_i^{B'})
                       =o\left(((\log j)^2/j)^{B'}\right).
$$
这与 $c_i\gtrsim j^{-B}$ 矛盾。于是 (1) 全部成立。这里的任意对数幂不能自动改成半径的某个固定负幂。
