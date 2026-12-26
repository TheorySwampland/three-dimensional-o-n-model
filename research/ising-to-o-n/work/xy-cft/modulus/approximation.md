# 形状逼近的两个频率权

**研究推导，待复核。** 取三维零场自由 XY 在 $\beta_\chi$ 的[非零全格距弱极限 W](../normalization.md)。令 $u$ 为[外楔交的嵌入](../atlas/causal.md)，沿用[弱虚移](../atlas/pencil.md)中的 $B,C,\mathcal D$，这里 $C$ 表非负闭形式。记 $\gamma$ 为[内部整过去锥的图差](../atlas/lower.md)，允许 $+\infty$。$\gamma=0$ 已给全阶磁共形。

对实边上 $u$ 的范数 Lebesgue 点 $t>0$ 令
$$
       \delta(t)=1-\|u(t)\|^2,\qquad
       N_t(a)^2=t\|a\|^2+t^{-1}C[a]\quad(a\in\mathcal D).
$$
下极限总沿这些点。$\delta$ 是一次向量在外楔交零半径上的漏失。仅 W 时保留它。[二进压强前缀均值有界](../modular/density.md)足以让它几乎处处为零，标准柱曲率 H 给此附加条件。[单点场的向量性](../atlas/vector.md)不需要压强，但只限制正质量上的自旋，尚未令 $\delta$ 消失。

## 结论

任意选 $a_t\in\mathcal D$，不需要可测性或一致的域上界。有绝对常数 $K$ 使
$$
 \boxed{\quad
  \frac{\gamma}{\pi}
        \le \liminf_{t\to\infty}\left\{
              \frac t2\delta(t)-B[a_t]+K N_t(u(t)-a_t)^2\right\}.
       \quad}                                                     \tag{1}
$$
特别地，令 $j$ 为[楔模共轭在重数空间的实现](../modular/shape.md#实结构的一个充分条件)，$\mathscr A$ 为实形状读数 $\Phi_f$ 生成的含幺复多项式代数。若有一列 $t\to\infty$ 使
$$
    t\delta(t)\longrightarrow0,\qquad
    \inf_{jw=w\in\mathcal D,\ F\in\mathscr A}
          \left\{t\|u(t)-Fw\|^2+\frac{C[u(t)-Fw]}t\right\}
                      \longrightarrow0,                          \tag{2}
$$
则全场磁矩共形。每个频率允许各选一枚实向量及其形状多项式。无需对其它向量作稠密性假设，也不要求 $C[u(t)-Fw]$ 趋零。这里 $B[Fw]=0$，因为实多项式 $F_1,F_2$ 给 $B(F_1w,F_2w)=B(w,F_1F_2w)$，由交换性和 Hermitian 性此数为实，由反实性又为纯虚。对 $F$ 分实虚两部分即得。

## 高度二仍保留图差常数

记内截锥的解析向量为 $u_{\rm in}$。将[两个同阈值的下区间包含](../atlas/causal.md#三种半径)对四次幂作尾积分，再用两份[上移乘子](../atlas/causal.md#有方向的嵌入)，得
$$
  1-\|u(t+2i)\|^2\ge 1-\|u_{\rm in}(t+2i)\|^2 .
$$
具体先对 $x$ 紧支测试 $h$ 比较两份半径平方的像范数，Fourier 端权为 $|\widehat{e^{2x}h}(t)|^2$，由稠密性及连续性逐点成立。没有交换任何两份半径算子。

用[固定复角到高度一的证明](../atlas/lower.md#从固定复角到高度一)，将比较点改成 $-t+2i$ 和 $-t+i\epsilon t$。伪双曲距离相应为 $(\epsilon t-2)/(\epsilon t+2)$。同一 Schwarz–Pick 估计给
$$
 \liminf_{t\to\infty}\frac t2(1-\|u_{\rm in}(t+2i)\|^2)
   \ge \frac4\epsilon\frac{1-\sqrt{m_\epsilon}}{1+\sqrt{m_\epsilon}},
 \qquad
 m_\epsilon=\int_{\mathbb R}e^{-2\arctan(\epsilon)\lambda}\,d\mu(\lambda),
$$
其中 $\mu$ 是内部整锥的模偏移律。这里用实结构给两侧同一范数。令 $\epsilon\downarrow0$，右边趋于 $\gamma/\pi$，含无穷的情形。所以上述外部左侧同样下控 $\gamma/\pi$。

## 保留两项平方

写 $z=t+i,\ d=z^2+\nu^2,\ D=|d|,\ u_0=u(t),\ v=d\,u(t+2i)/D$，其中 $\nu=3/2-\Delta$。取[弱虚移 (2)](../atlas/pencil.md#结论)与 $u_0$ 的配对并取实部，得到精确式
$$
 \begin{aligned}
  \frac D{2t}(1-\|v\|^2)
     &=\frac D{2t}\delta(t)+\frac{D-t^2+1}{t}\|u_0\|^2
         -B[u_0]-\frac{C[u_0]}t-\frac D{2t}\|u_0-v\|^2 .
 \end{aligned}                                                    \tag{3}
$$
因 $D=t^2+O(1)$，直接有
$$
  \frac\gamma\pi\le\liminf_{t\to\infty}
       \left\{\frac t2\delta(t)-B[u_0]-\frac{C[u_0]}t
                  -\frac t2\|u_0-v\|^2\right\}.                  \tag{4}
$$
特别在附加压强条件下，非共形迫使 $B[u(t)]\le-c$ 几乎处处在大正频率成立，某个 $c>0$。

现在写 $e=u_0-a_t$。由同一虚移等式及第二槽线性，
$$
 \begin{aligned}
  B[u_0]&=B[a_t]+2\Re B(e,u_0)-B[e],\\
  B(e,u_0)&=\frac D z\langle e,v-u_0\rangle
          +\frac{D-z^2}z\langle e,u_0\rangle-\frac1z C(e,u_0).
 \end{aligned}
$$
第一项的二倍模至多 $D\|v-u_0\|^2/(2t)+2tD\|e\|^2/|z|^2$。第二项的二倍模为 $O(\|e\|)$，第三项的二倍模至多 $C[u_0]/t+t C[e]/|z|^2$。最后 $|B[e]|\le 2\|e\|\sqrt{C[e]}\le N_t(e)^2$。将这些估计代入 (3)，两项负平方恰可支付含 $v-u_0$ 及 $C[u_0]$ 的费用，余下至多 $K N_t(e)^2+O(1/t)$。由高度二下界得到 (1)。

[两枚磁腿的两点形状迹](../coboundary/fiber.md)只在 $\mathcal D$ 的反对偶给出。尚未将这些迹提升为 (2) 所需的逼近，也没有从 Hilbert 范数单独的谱重数推出 (2)。
