# 用同一份删角通道保留整个代数上的完全正分量

**原格定理，研究推导待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的[角区容量](capacity.md)。以下只用原格四项熵差 $g$，允许 $g>0$，不加带权压强或旋转平均条件。一个通道可同时用于所有矩阵大小和所有输入。输出在实际补区的代数中，压到物理空间后，以完全正序保留恒等表示的一个分量。其余分量的消去仍缺。

## 几何和结论

沿一份自由超滤工作。用 $\widehat{\mathcal H}$ 表真平面整个 Hilbert 超积，$\mathcal K$ 表[物理真空生成部分](../equality/physical.md#物理空间)。用 $[Y]$ 表一致有界的原格算子列在超积上的作用，$b$ 表压到 $\mathcal K$。对平面区域 $G$，记 $\mathcal C(G)$ 为支在 $G$ 的这些 $[Y]$ 的集合，$\mathcal N(G)=b(\mathcal C(G))'$。写
$$
      W=A F L,\qquad W^c=B E,\qquad Q=A F B,\qquad D=A L E ,
$$
并置
$$
 \begin{aligned}
   M&=\mathcal N(Q^c)\cap\mathcal N(W),\\
   g&=\lim_{\mathscr U}\big[S(AF)-S(F)+S(AL)-S(L)\big].
 \end{aligned}
$$
只需 $W$ 逐格有限。因真空纯，方括号正是 $I_\Omega(A:W^c\mid F)$。以下设 $g<\infty$。有正规保单位完全正映射
$$
     \Theta:M\longrightarrow \mathcal C(D)' \ \subset\
                                      \mathcal B(\widehat{\mathcal H})
$$
及 $0\le a\le1$ 属于 $M'$，使
$$
 \boxed{\qquad
        \omega(a)\ge e^{-g},\qquad b\Theta(T)=aT+\Psi(T),\qquad
       \Psi:M\to\mathcal B(\mathcal K)\ \text{正规完全正}.
       \qquad}                                                       \tag{1}
$$
这里 $\omega$ 为真空态。在整个超积上，$\mathcal C(D)'=\mathcal C(D^c)''$。这是[同时纯化](../action/recovery.md#同时搬动一组向量)的直接推论。对左边的一个酉，任意有限向量表与其像在 $D$ 连同表标号上的边缘迹距必沿超滤趋零，否则逐格取迹距见证同它对 $\mathcal C(D)$ 的对易矛盾。于是这份酉在每张有限表上都可由 $D^c$ 的酉逼近，得到所需包含。反向由原格对易。

特别地，若 $\rho$ 是 $\mathcal B(\mathcal K)$ 上任一正规态且在 $M'$ 上等于真空，$\|T\|\le1$，则
$$
 \begin{aligned}
  |\rho(b\Theta(T)-T)| &\le 2(1-e^{-g}),\\
  \rho\big((b\Theta(T)-T)^*(b\Theta(T)-T)\big)&\le4(1-e^{-g}).
 \end{aligned}                                                       \tag{2}
$$
同样适用于把 (1) 张量任一矩阵恒等，$\rho$ 在 $M'\otimes1$ 上等于真空即可。确实 $\Psi(1)=1-a$，而 $(1-a)T$ 本身也给出单位像为 $1-a$ 的完全正映射。两者在收缩处的态值均以 $\rho(1-a)$ 为界，输出的模平方也各自不超过 $1-a$。

## 同一份通道及其纯化

在每个格距对 $A F W^c$ 用[条件信息恢复及有限熵逼近](../energy/remove.md#外部试验的删除)。将 $F\to FA$ 的恢复通道扩为等距，另把原 $A$ 原封搬到一份输出辅助。所得列等距叫 $J$，只动 $AF$，所有辅助记为 $\mathcal G$。恢复后的 $AFW^c$ 边缘同真空边缘的根保真度至少为
$\exp[-I_\Omega(A:W^c\mid F)/2]$ 减任意小量。由纯化变分，另有一份列等距 $J_0$，只动 $L$，使
$$
         |\langle[J_0]\Omega,[J]\Omega\rangle|\ge e^{-g/2}.           \tag{3}
$$
取逼近误差随格距趋零，必要时扩充输出辅助。对每个 $Y$ 支在 $D$，把其中的原 $A$ 换为对应的辅助寄存器得 $Y'$，于是
$$
                 [J][Y]=[Y'][J].
$$
$Y'$ 只用 $Q^c$ 与输出辅助，可以跨两处任意纠缠。

## 列空间上的两个表示

对 $G=Q^c,L,W$，令
$$
     \mathcal S_G =
        \overline{\operatorname{span}}\{[C]v:
                     C\text{ 为支在 }G\text{ 的一致有界列算子},
                     \ v\in\mathcal K\}.
$$
这是带 $\mathcal G$ 的整个输出超积内的闭空间。对 $T\in M$ 置
$$
                     \pi_G(T)[C]v=[C]Tv .                           \tag{4}
$$
式 (4) 在每个 $\mathcal S_G$ 上都给出正规保单位表示。对任意有限列 $C_i$，矩阵 $(b([C_i^* C_j]))_{ij}$ 正且与 $1\otimes T$ 对易，因为 $M\subset\mathcal N(G)$。故 (4) 在有限和上良定义，范数至多 $\|T\|$。同一矩阵给出伴随关系，乘法由公式直得，稠密集上的矩阵元正规即得正规性。

两份大空间 $\mathcal S_{Q^c}$ 及 $\mathcal S_W$ 中，$\mathcal S_L$ 都是约化空间，限制表示都为 $\pi_L$。另有 $[J]\mathcal K\subset\mathcal S_W$，及
$$
         [J]T=\pi_W(T)[J]\quad\text{在 }\mathcal K\text{ 上}.
$$
令 $e$ 为到 $\mathcal S_L$ 的投影，$V=[J]|_{\mathcal K}$。于是
$$
                   eVT=\pi_L(T)eV,\qquad a=V^* e V\in M'.
$$
式 (3) 同 $[J_0]\Omega\in\mathcal S_L$ 给出 $\omega(a)\ge e^{-g}$。

## 压回输入端

每个 $[Y']$ 及其伴随保持 $\mathcal S_{Q^c}$，因为左乘后仍是同一侧的列算子。由 (4) 得 $[Y']$ 在该空间与 $\pi_{Q^c}(T)$ 对易。把 $\pi_{Q^c}(T)$ 在正交补上直和 $\omega(T)1$，所得正规保单位完全正映射记为 $\Lambda(T)$。置
$$
                  \Theta(T)=[J]^*\Lambda(T)[J].
$$
由列等距的交织和伴随交织，$\Theta(T)\in\mathcal C(D)'$。在 $V^*\Lambda(T)V$ 中按 $e$ 分两项，第一项由 (4) 等于 $aT$，第二项 $V^*(1-e)\Lambda(T)(1-e)V$ 完全正。这证明 (1)。

若在固定的 $M,D$ 上有一列这样的比较使 $\omega(a)\to1$，并有 $M\Omega$ 稠密或所有 $W$ 被同一固定有界区域包含，则 $M\subset\mathcal N(D)$。事实上 $[J]v$ 到 $\mathcal S_L$ 的距离对 $v=T\Omega$ 趋零。若 $M\Omega$ 未必稠密，可先取 $v$ 为[共同远处的制备](../equality/physical.md#保持同一循环空间的局部制备)，要求所有 $W$ 被同一固定有界区域包含。这样的制备保持 $\mathcal K$ 且与 $[J]$、$L$ 上的列算子对易，故同有此距离趋零。由稠密性，$a$ 强趋一，(1) 使 $b\Theta(T)$ 强趋 $T$。为得对易还需回到整个超积。对固定 $T$，
$$
   \|\Theta(T)v-Tv\|
       \le 2\|T\|\,\|(1-e)Vv\|
$$
由 $e$ 上的交织和 $[J]^*[J]=1$ 得出，对伴随亦同。以此对每个 $[Y]\in\mathcal C(D)$ 测矩阵元即可。这里的 $J,e$ 可以随所选比较而变。

有界 $g$ 本身只给出 (1) 中的**正**真空权重。压缩 $b$ 一般不保乘法，因此没有直接把 $\Theta$ 压成到 $\mathcal N(D)$ 的条件期望，也没有从 $\omega(a)>0$ 推出 $a=1$。
