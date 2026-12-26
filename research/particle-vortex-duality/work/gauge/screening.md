# 有质量窗口的极化、磁通涨落与谱

**研究推导，待复核。** 在[有质量短距窗口](crossover.md)取 $r\downarrow0$，$t\ge0$，$r\sqrt t\to m<\infty$。写 $Y=J/c_e$，$c_e=e/(2\pi)$，
$$
          V_r(h)=r^{-3/2}Y(h(\cdot/r)),\qquad \alpha=e^2 r .
$$
$U_r,K_r$ 及 $O_f,\Phi_b,\Lambda_m$ 用所引页的归一。实向量窗 $h$ 取 Schwartz 类。定义横向势 $b_h$ 为
$$
       \widehat b_h(k)=\frac{i k\times\widehat h(k)}{|k|^2},
                    \qquad \operatorname{curl} b_h=P_T h .
$$

## 极化与全窗极限

对 $s\ge0$ 定义
$$
       \Pi_m(s)=\frac1{2\pi}\int_0^1
                     (\sqrt{m^2+x(1-x)s}-m)\,dx .
$$
则
$$
 \boxed{\begin{aligned}
     \lim\mathbb E K_r(b)^2
         &=\int \Pi_m(|k|^2)|\widehat b_T(k)|^2\,\frac{d^3k}{(2\pi)^3},\\
     \lim\frac{\|P_T h\|^2-\mathbb E V_r(h)^2}{\alpha}
         &=\int\frac{\Pi_m(|k|^2)}{|k|^2}
                          |\widehat h_T(k)|^2\,\frac{d^3k}{(2\pi)^3},
 \end{aligned}}                                                     \tag{1}
$$
$b$ 可取实 Schwartz 联络或 $b_h$。所有更高阶系数都有同一回路表达。对任意 $n\ge2$，
$$
           \lim\alpha^{-n}\operatorname{cum}_{2n}(V_r(h))
                     =(-1)^n\int\Phi_{b_h}^{2n}\,d\Lambda_m .       \tag{2}
$$
有非零横向部分时，积分严格正。热场的任意 $j\ge1$ 枚槽和 $2n\ge2$ 枚磁通槽满足
$$
 \lim\alpha^{-n}\operatorname{cum}
    (U_r(f_1),\ldots,U_r(f_j),V_r(h_1),\ldots,V_r(h_{2n}))
       =(-1)^n \int\prod_{l=1}^j O_{f_l}\prod_{d=1}^{2n}\Phi_{b_{h_d}}
                                                    \,d\Lambda_m .  \tag{3}
$$
故 $V_r$ 的自由极限是横向 Maxwell 白噪声，与热极限独立。这些公式包括重叠窗。任意有限 $r$ 下有
$$
 \log\mathbb E e^{iV_r(h)}
       =-\tfrac12\|P_T h\|^2+\sum_{n=1}^l
               \frac{\alpha^n}{(2n)!}\operatorname{cum}_{2n} K_r(b_h)
                                    +O_{h,l}(\alpha^{l+1}) .        \tag{4}
$$
各系数趋于上述回路积分。将其中第一个系数换成其极限给 $o(\alpha)$ 精度；并未将低阶系数的收敛速率提高到任意次幂。

## 横向势的读数

对 $b_h$ 在频率原点外取平滑二进分割，第 $j\in\mathbb Z$ 份有
$$
         b_j(x)=2^{2j} v_j(2^j x),\qquad
          K_r(b_j)=2^j K_{r/2^j}(v_j).
$$
$v_j$ 在 Schwartz 空间有界，$j>0$ 时每个半范数至多 $C_N 2^{-Nj}$，任意固定 $N$。对 $u\le1$，$K_u(v)$ 的每阶矩由[短距模板的估计](connection.md#放回任意物理长度)及[全正质量比较 (3)](crossover.md#不同质量下的正核)按有限 Schwartz 半范数控制。远离 $u=0$ 及 $u\ge1$ 时也可直接用[横向次高斯源](../diagonal/matter.md#有限格与极限)，参数为 $\|\operatorname{curl}v\|/(e\sqrt u)$。故上述分解在所有固定阶矩范数中一致绝对可和。对每个 $r$ 的和按 $\dot H^1$ 恢复原物质流，极限按 $\dot H^{1/2}$ 和[线积分等距](loop.md#结论)恢复 $\Phi_{b_h}$。在回路侧，高阶绝对积分可取偶次，用[无质量高阶累积量](loop.md#由有限格求积分)及[迹类连续性](determinant.md#四次迹类和实轴)于分割的余项，再用 $\Lambda_m\le\Lambda$。故[有质量窗口 (1)](crossover.md#结论)包括 $b_h$ 的一切联合矩。

## 闭桥计算

固定时长 $u$，用零根闭桥 $B$。对 $k\ne0$，
$$
      L_k=\int_0^u e^{ik\cdot B_s}\circ d B_s,\qquad
                          k\cdot L_k=0 .
$$
最后一式是链式法则及闭合。垂直于 $k$ 的两个方向是与相位独立的标准实闭桥。条件于纵向分量，将每个横向桥表示为 $W_s-s W_u/u$，其中 $W$ 为独立标准布朗运动。积分的条件二次矩在每个横向方向为
$$
               u-\frac1u\left|\int_0^u e^{ik\cdot B_s}\,ds\right|^2 ,
$$
横向交叉矩零。可直接用中点和取极限，因给定相位轨道后其为确定连续函数的高斯积分。由闭桥增量方差 $|s-s'|(1-|s-s'|/u)$，上式期望等于
$$
             u\int_0^1(1-e^{-|k|^2u x(1-x)/2})\,dx .
$$
对根点平移的 $b$ 用 Parseval，读得每时长的线积分二次型。严格地，可先对分片中点和作 Fourier 变换，单频率横向二阶矩由 $u$ 控制。对横向 Schwartz 联络即可由支配收敛传递，一般窗可先将 $P_T b$ 的频率截在原点外有界环带，用[线积分等距式](loop.md#结论)恢复，梯度不贡献。于是乘 $e^{-m^2u/2}/(u(2\pi u)^{3/2})$ 对 $u$ 积分。用
$$
   \int_0^\infty(e^{-a u/2}-e^{-b u/2})(2\pi u)^{-3/2}\,du
                  =(\sqrt b-\sqrt a)/(2\pi),\qquad 0\le a\le b ,
$$
即得 (1) 第一式。

## 磁通的各次项

[源变换](joint.md#两份联合律)的缩放形式为
$$
   \mathbb E e^{iU_r(f)+iV_r(h)}
       = e^{-\|P_T h\|^2/2}
                \mathbb E_{\rm mat} e^{iU_r(f)+\sqrt\alpha K_r(b_h)} .
$$
确实 $\operatorname{curl}(r^{-1}b_h(\cdot/r))/e$ 正好是 $V_r$ 的横向窗除以 $\sqrt\alpha$。固定 $r$ 用整函数延拓，右边线性项的符号由物质流反号对称任选。二阶给 (1) 第二式，较高及含热槽的系数按[同一份补偿 Poisson 回路](crossover.md#结论)的累积量逐项给 (2)–(3)。奇数个磁通槽全零。利用 $\sqrt\alpha K_r(b_h)$ 的统一次高斯矩和未乘 $\sqrt\alpha$ 的固定阶矩界，以 Cauchy–Schwarz 估指数级数截断余项，偶次截到 $2l$ 后为 $O_{h,l}(\alpha^{l+1})$。取零附近的普通对数级数即得 (4)。同一估计容许热特征因子，取极限得所述独立性。这里对 $K,Y$ 分别取两份与 $T$ 相联的概率律即可。

## 单流谱的移动尺度

以下取具备[正谱表示](spectrum.md#从法向读数取零横动量)的真空，尤其包括所有可微点及两侧真空。记归一化横向乘子 $f_t$、质量谱 $\rho_t$、$w_t=\rho_t(\{0\})$。定义正半轴上的测度
$$
      \sigma_r(E)=\alpha^{-1}\rho_t(\{M:rM\in E\}),
                        \qquad E\subset(0,\infty).
$$
则在 $s>0$ 上局部一致，包含任意固定阶导数，
$$
 \boxed{\quad
   \frac{1-f_t(s/r^2)}{\alpha}
        \ \longrightarrow\ \frac{\Pi_m(s)}s
        =\int_0^\infty \frac{z^2}{s+z^2}\,d\sigma_m^*(z),\qquad
       d\sigma_m^*(z)=
             \frac{(1-4m^2/z^2)_+}{8\pi z^2}\,dz .
 \quad}                                                            \tag{5}
$$
并且 $z^2(1+z^2)^{-1}d\sigma_r$ 在 $[0,\infty]$ 上弱收敛至相同加权的 $d\sigma_m^*$。证明如下。由[包括零谱的归一化](spectrum.md#受控参考质量以上的归一化)，左侧为 $\int z^2(s+z^2)^{-1}d\sigma_r$。在 $s=1$ 值有界，由[中心高动量界](ultraviolet.md#结论)及 $f_t\ge f_0$。故加权测度在紧化空间可以取弱聚点。沿每一子列极限，乘子在 $s>0$ 及其任意固定阶导数局部一致收敛，因为所测函数 $(1+z^2)/(s+z^2)$ 及导数连续且紧段一致有界。取频率支在任一环带内的测试，(1) 第二式唯一确定这个连续极限为 $\Pi_m(s)/s$。直接积分验证 (5) 最右式，两者在 $m>0$ 均为
$$
       \frac1{8\pi}\left[
         \frac{1+4m^2/s}{\sqrt s}\arctan\frac{\sqrt s}{2m}
                         -\frac{2m}{s}\right],
$$
$m=0$ 时均为 $1/(16\sqrt s)$。在 $s=1$ 处的所有导数给出加权测度在 $(1+z^2)^{-1}$ 上的全矩，故其唯一，亦无端点原子。

特别令 $r=t^{-1/2}$，$m=1$。对任意 $z_0>0$，
$$
      \lim_{t\to\infty}\frac{\sqrt t}{e^2}
                  \rho_t([z_0\sqrt t,\infty))
        =\frac1{8\pi}\left(\frac1A-\frac4{3A^3}\right),
                    \qquad A=\max(z_0,2).
$$
取 $0<z_0<2$，得到
$$
            \liminf_{t\to\infty}\frac{\sqrt t}{e^2}(1-w_t)
                                  \ge\frac1{24\pi}.                \tag{6}
$$
等号所需的另一侧控制恰是对某个 $0<z_0<2$，
$\rho_t((0,z_0\sqrt t))=o(e^2/\sqrt t)$。加权弱收敛允许一部分正质量谱在重标时趋零，故不能直接由 (5) 取 $s=0$。本页没有把 $2\sqrt t$ 视为实际谱底。
