# 两个交换的正向包含之间可以按谱序相减

**研究推导，待复核。** 这是一条用于[同一光面的取交取并](horizon.md)的算子引理。先给不要求模结构的证明，再给磁楔可用的第二种证明。

## 相减

设 $\mathcal M$ 是 Hilbert 空间上的冯诺依曼代数，$D,Q$ 为强交换的自伴算子，
$$
        0\le D\le Q,\qquad U_L(t)=e^{-itL}.
$$
算子序在共同谱中理解。称 $L$ 给正向包含，若
$$
               U_L(t)\mathcal M U_L(-t)\subset\mathcal M
                         \qquad(t\ge0).
$$
假定 $D,Q$ 都给正向包含，则
$$
           \boxed{\qquad Q-D\ \text{给正向包含}.\qquad}              \tag{1}
$$

写 $K=Q-D$。对每个 $X\in\mathcal M$ 和 $Y\in\mathcal M'$，令
$$
     C(u,v)=[U_D(u)U_K(v)X U_K(-v)U_D(-u),Y].
$$
当 $u\ge v\ge0$ 时，$U_D(u)U_K(v)=U_D(u-v)U_Q(v)$，故 $C(u,v)=0$。改用
$$
     T=(u+v)/2,\quad x=(u-v)/2,\qquad
                U_D(u)U_K(v)=e^{-iTQ}e^{-ix(D-K)} .
$$
联合谱满足 $|D-K|\le Q$。已知消失区为 $T\ge x\ge0$。由[局部波方程延拓](wave.md#回到时间零面)，若交换子在竖直时段
$$
                       x=x_0,\quad |T-T_0|<h
$$
的开邻域内消失，则 $T=T_0,\ |x-x_0|<h$ 时也消失。

具体地，取两端在 $Q\le L$ 上的矩阵元。以 $E,p$ 为 $T,x$ 的频率，谱支撑在 $|p|\le |E|+2L$，时间反号不影响该结论。对任一缩短的闭时段作小支撑 Gevrey 平滑，阶数在一与二之间。在额外空间坐标 $z$ 上乘 Fourier 乘子 $\cos(z\sqrt{E^2-p^2})$。按引文的谱支撑估计可逐次微分，得到波方程解。在 $z=0$ 面沿该时段有零函数值和零法导数，解析系数非特征唯一性先给一根细管，再用
$$
          \sqrt{(x-x_0)^2+z^2}+\sqrt{(T-T_0)^2+\epsilon^2}=b
$$
向外扫到缩短时段的半宽。首次接触若存在，必在细管以外，此面实解析且非特征，矛盾。令 $\epsilon$ 和平滑半径趋零，再取任意缩短时段即可。全程只用这两个酉群及其谱锥。

固定 $T_0>|x|$，取 $0<x_0<T_0$ 充分小使 $|x-x_0|<T_0-x_0$。上述竖段的 $h$ 可在这两个量之间取，且整段有邻域落在已知消失区。于是交换子在 $T>|x|$ 上消失。由强连续性，在 $u=0,v\ge0$ 上也消失。这就给出 (1)。

## 有共同循环代数时

若 $\mathcal M$ 另有循环分离向量 $\Omega$，两个酉群都保持 $\Omega$，则也可以只用实模空间。取 $V_t=\Delta^{-it/(2\pi)}$ 和模共轭 $J$。按 [Borchers 定理](https://arxiv.org/pdf/1806.04967#page=9)，对 $L=D,Q$，
$$
     V_t U_L(s)V_{-t}=U_L(e^{-t}s),\qquad J U_L(s)J=U_L(-s).
$$
对差 $K$ 仍成立。$K\ge0$，故 $V_t U_K(s)V_{-t}$ 在 $0\le\Im t\le\pi$ 有有界延拓，$s\ge0$。在上边 $t=i\pi$ 取 $U_K(-s)$。对 $\Delta^{1/2}$ 的定义域这给
$$
         \Delta^{1/2} U_K(s)\xi=U_K(-s)\Delta^{1/2}\xi .
$$
确实将延拓值乘 $V_z\xi$，先在左边截模谱，取上边值再用闭性即可。故 $U_K(s)$ 保持 Tomita 不动实空间 $E_{\mathcal M}$。

于是 $\mathcal N=U_K(s)\mathcal M U_K(-s)$ 有 $E_{\mathcal N}\subset E_{\mathcal M}$。两代数有共同循环子代数
$$
            \mathcal B=U_Q(s)\mathcal M U_Q(-s),
$$
包含于 $\mathcal N$ 因 $D$ 给正向包含。对 $X\in\mathcal N,Y\in\mathcal M'$，实空间包含先对自伴元素给出 $\omega([X,Y])=0$，再用复线性放开。将 $X$ 换成 $Z_1^* X Z_2$，其中 $Z_i\in\mathcal B$，则
$\langle Z_1\Omega,[X,Y]Z_2\Omega\rangle=0$。由循环性得 $X\in\mathcal M$。这个最后步骤需要共同循环子代数。

## 两份上界取最小

现在取[折线切口](horizon.md)的 $\mathcal M=M(W)$。设 $D$ 非负、保持真空并给正向包含，与所有 $P_f$ 强对易且有 $V_t D V_{-t}=e^{-t}D$。若两份非负折线 $g,h$ 给出 $D\le P_g,\ D\le P_h$，则
$$
                 \boxed{D\le P_{\min(g,h)}.}                         \tag{2}
$$
由 (1)，$P_g-D$ 与 $P_h-D$ 均给正向包含，所以对 $s\ge0$，
$$
           \mathcal A_{sg}\vee\mathcal A_{sh}
                   \subset U_D(s)\mathcal M U_D(-s).
$$
左边为 $\mathcal A_{s\min(g,h)}$。因而 $L=P_{\min(g,h)}-D$ 给正向包含。它与 $D$ 及各 $P_f$ 强对易，暂不知符号，但 $V_tLV_{-t}=e^{-t}L$。于是 $U_L(1)\mathcal M U_L(-1)$ 对 $\mathcal M$ 有半侧模包含，且模群为 $U_L(1-e^{-t})V_t$。由[半侧模包含的正生成元结论](horizon.md#半侧模包含)有 $L\ge0$。这就证明了 (2)。这里只须两份**代数的并**为最小值代数，仅有实空间的谱夹逼不能直接替代这一步。
