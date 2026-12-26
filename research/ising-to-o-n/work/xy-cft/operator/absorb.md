# 从一座空盒的命中到整行指数尾

**研究推导，待复核。** 三维最近邻铁磁 XY，$\beta_\chi$ 零场自由态。用[单根比较 (1)](../twoleg/jump.md)的最优常数 $A=A_L(s)$，固定 $L\ge10$。记 $X_s$ 为零场点积盒和，$u_s=X_s/s^3$。齐次场 $h>0$ 下 $m=M(h)$，$K_h(x,y)=\langle\sin\theta_x\sin\theta_y\rangle_h$。横向指数质量 $m_T$ 按[横向轴质量](../../lee/screen.md#屏蔽判据)定义。

## 一次尺度的结论

存在只依赖 $L$ 的 $c,C>0$。若
$$
               A\,m^2/u_s\le c,\qquad s^3 hm\le1,                 \tag{1}
$$
则以 $\alpha=c/(1+A m/(h X_s))$ 有
$$
   \boxed{\quad
    \frac{h}{m}\sum_y K_h(x,y)e^{\alpha |y-x|_\infty/s}
            \le C,\qquad
                     s m_T(h)\ge\alpha .
   \quad}                                                          \tag{2}
$$
这里 $A$ 的定义只涉及场在大盒外的局部问题。下面在原齐次场的每一条路上计数，将其同时用于所有需要去场的盒。不需对先前走过的支撑作形状假设。

### 一座盒的首次入口

取[有标记的吸收路](../../large-charge/clock.md)，未归一记为 $\mu_{xh,h}$，从 $x$ 起，终点 $Z$ 的测度为 $hK_h(x,\cdot)$。先取充分大的自由盒，再送穷竭。固定 $s,h$ 时所有访问事件及端点律均能过极限。确实每步停止概率至少 $h/(h+6\beta_\chi)$。固定有限步及振幅改动只在有限点读配分比和磁化，可由原正场局部极限取得。下文先固定每个网格中心过极限，再作整行求和。

在网格 $x+s\mathbb Z^3$ 上记
$$
       P_z=\mu_{xh,h}\{\text{命中 }Q_s(z)\},\quad
       P_z^+=\mu_{xh,h}\{\text{命中 }Q_{(L+1)s}(z)\},\qquad
       D_z=\mu_{xh,h}\{Z\in Q_{(L+1)s}(z)\}.
$$
当 $x$ 在放大盒外，令 $b=h\mathbf1_{Q_{Ls}(z)^c}$。只在这一次估计内开洞。两端位置都在洞外时，换成 $b$ 增大每条路的权重，且增大倍数至多 $e^{C_L s^3 hm}$。确实若 $p$ 为末振幅，实路密度的相对因子是
$$
       \frac{Z_p(b)/Z_p(h)}{Z_{\mathbf1}(b)/Z_{\mathbf1}(h)} .
$$
由 Ginibre 及沿补回的场积分，分子至多一、至少为分母，分母至少 $e^{-h |Q_{Ls}| m}$。这里场端权在比较前后相同。若终点在洞内，先由 $D_z$ 全部支付。

取 $F$ 为 $Q_{3s}(z)$ 上均匀概率。按[首入以后撤场 (6)](../comparison/entry.md#首入后撤掉纵场)，对 $b$ 的路在首次到达 $Q_{(L+1)s}(z)$ 时停下，取余振幅 $p$ 和入点 $y$，未读此处停留。余图的 $Q_{Ls}(z)$ 完整，局部磁化不超过 $m$。用 $f=m$ 作单根比较的上盖，再用
$$
           G_0^p(y,F)\le2K_b^p(y,F)+m\,m_b^p(y) .
$$
第一项可沿真实前缀重拼到 $F$，第二项可接到全部实际场端。因此
$$
 \begin{aligned}
 P_z
  &\le D_z+\frac{A m}{u_s}
                [\,2K_b(x,F)+m\,\mu_{xb,b}
                             \{\text{命中 }Q_{(L+1)s}(z)\}\,]\\
  &\le C_L\big(1+A m/(h X_s)\big)D_z
                         + C_L A(m^2/u_s)P_z^+ .                    \tag{3}
 \end{aligned}
$$
第二行对 $K_b(x,F)$ 也可用上述路密度比较。它读取两枚指定普通端点，没有变动的场端权，故即使 $F$ 在洞内仍可如此。其原场值至多 $D_z/(h|Q_{3s}|)$。其余那项只把空洞外的实际场端放回全场，代价至多同一固定倍数。

### 带权计数

令 $W_z=e^{\alpha\min(|z-x|_\infty/s,N)}$，$0<\alpha\le1$。相距 $O_L(s)$ 的权可比。放大盒可用固定个相邻网格盒覆盖，每点至多计固定次。故在 (3) 乘 $W_z$ 求和，靠近 $x$ 未用 (3) 的有限多个点以 $C_L m$ 支付。因原路径步数有有限均值，截权后的和有限。在 (1) 取 $c$ 充分小，吸收全部 $P_z^+$ 项，得
$$
          \sum_z W_z P_z\le C_L m+
          C_L\big(1+A m/(h X_s)\big)
                      \int e^{\alpha\min(|Z-x|_\infty/s,N)}
                                             d\mu_{xh,h}.           \tag{4}
$$

逐条路径上，从半径零到终点半径之前每一个距离是 $s$ 的整数倍的格壳都要访问。将每次这样的访问交给一座含该点的网格盒，同一座至多接三档。沿半径对指数权作差，得到
$$
      e^{\alpha\min(|Z-x|_\infty/s,N)}
           \le 1+C\alpha\sum_z W_z
                                \mathbf1_{\{\text{命中 } Q_s(z)\}}.
$$
将此式积分再代入 (4)，按 (2) 的 $\alpha$ 再吸收一次。令 $N\to\infty$ 即证 (2)。同法以路径最远点代替终点，得最远访问距离在同一单位也有一致小指数矩。

## 正密度的真实质量

取[齐次压强](pressure.md)的 $\mathcal E,\epsilon,H_s$。对任意 $\delta>0$，可取 $\mathcal F\subset\mathcal E$，$\bar d(\mathcal E\setminus\mathcal F)<\delta$，使该文 (2) 以及以下结论同时成立。在 $j\in\mathcal F,\ s=2^j$，对任意紧区间 $I\subset(0,\infty)$ 和 $h=tH_s,\ t\in I$，
$$
 \boxed{\quad s m_T(h)\asymp_I1,\qquad
        \frac{h}{M(h)}\sum_y K_h(0,y)e^{c_I |y|_\infty/s}\le C_I .
 \quad}                                                            \tag{5}
$$
并有固定 $c_0,C_0>0$ 使[化学势压强](../../lee/potential.md)满足
$$
                   g_{\beta_\chi}(c_0/s)\le C_0 s^{-3}.             \tag{6}
$$
不假设 W。常数允许依赖保留指标的选择。

确实 $\mathcal E\subset\mathcal R_{\epsilon/2}$，由[二荷增长纪录的命中界 (2)](../twoleg/density.md#结论)有 $A_L(s)\lesssim1$，且 $u_s\asymp a_s^2$。取 $h_s^+$ 使 $M(h_s^+)=\epsilon_*a_s$，$\epsilon_*>0$ 取到满足 (1)。按[磁化固定倍率的长度预算 (5)](pressure.md#在磁化的固定倍率上收取对数长度)，只损任意小上密度可有 $\tau H_s\le h_s^+\le H_s$，$\tau>0$ 固定。故在 (2) 中有 $\alpha\gtrsim1$。化学势结论随即由[屏蔽判据 (4)](../../lee/screen.md#屏蔽判据)得到。

由[吸收路的质量比较 (2)](../../large-charge/clock.md#事件与质量)，在 $h=tH_s$ 有 $s m_T(h)\gtrsim_I1$。反向及 (5) 的行和可直接用轴向反射谱。沿轴的 $K_h(0,ne_1)$ 是正指数的混合，谱支于能量至少 $m_T(h)$。后一点也可先用加权行和的定义排除更低的能量。取固定小 $c_I'>0$，在距离 $r=\lfloor c_I' s\rfloor$ 有
$$
     2 K_h(0,r e_1)\ge g_r-M(h)^2\gtrsim_I g_s
$$
由轴值下降和 $M(h)\lesssim_I a_s$；半距值至多 $C_I g_s$，由纪录历史。两者之比给出 $m_T(h)\lesssim_I1/s$。同一谱在距离 $s$ 以后给 $K_h(0,ne_1)\lesssim_I g_s e^{-c_I n/s}$，最大位移方向作反射 Cauchy 即得一般点上界。近区用 Ward 行和，远区直接求和得 (5)。

还记 $P_i(y)=\langle\sin2\theta_i\sin\theta_y\rangle_h$ 和 $L_{iy}=\langle\sin2\theta_i\sin2\theta_y\rangle_h$。在 $|y-i|_\infty\ge s$，
$$
              L_{iy}\lesssim_I b_s^2 e^{-c_I |y-i|_\infty/s},
       \qquad P_i(y)\lesssim_I a_s b_s e^{-c_I |y-i|_\infty/s}.     \tag{7}
$$
确实 $0\le L\le4K_h$，由[实色抽路](../antibubble/remote.md#两个远端)或条件于幅度的 Ising 符号。其轴向谱有同一能量下界。距 $s/4$ 处 $L$ 的起始上界是 $C_I b_s^2$，取[压强证明最后一节](pressure.md#固定剂量及各导数)中的较小纪录半径 $r<s/8$，由[有场二荷上界 (2)](envelope.md#结论)和反射缩短。一般点及混合核仍用同一镜面上的 Cauchy。
