# 开形状上的单侧弱交换子与一次项的局部域

**函数分析引理，研究推导待复核。** 取[正半径算子笔](../modular/pencil.md)和[形状乘子](../modular/shape.md)的两条形式恒等式。记
$$
  L=1+C,\qquad \mathcal D=\operatorname{Dom}\sqrt L,\qquad
  \mathcal D_\infty=\bigcap_{m=1}^\infty\operatorname{Dom}L^m,\qquad b=B/2 .
$$
$\mathcal D$ 用 $\|\sqrt L\,\cdot\|$ 作范数。约定 $u$ 支在一片形状内指其共同谱测度集中于该处。令 $O$ 为[形状空间](../atlas/spectrum.md#两个切面的归一)的非空相对开集。在 $\mathcal D_\infty$ 上读
$$
             F(v,w)=i\big(b(v,Cw)-b(Cv,w)\big).
$$
只要求有限的 $K,K_0\ge0$ 满足
$$
 \boxed{\qquad F[w]\le K C[w]+K_0\|w\|^2
            \qquad(w\in\mathcal D_\infty,\quad \operatorname{supp}w\subset O).
        \qquad}                                                       \tag{1}
$$
这里的平滑用 $C$ 的幂。若换成有界 $C$ 谱带，不能保证还存在支在 $O$ 内的测试。

## 结论

固定有限组 $f_i\in C_c^\infty(\mathbb R;\mathbb R)$ 和一个闭盒 $V$，按 $\Phi=(\Phi_{f_i})_i$ 取其逆像，仍记作 $V$。要求将盒的各边扩张一个固定正量后逆像仍在 $O$ 中。对每个支在 $V$ 中的 $w\in\mathcal D$，有一个同样支在 $V$ 中的向量 $bw\in\mathcal V$，使
$$
      b(v,w)=\langle v,bw\rangle\quad(v\in\mathcal D),\qquad
                       \|bw\|\le c_V\|w\|_{\mathcal D} .             \tag{2}
$$
对支在 $V$ 中的 $w\in\operatorname{Dom}C$ 还有
$$
           2\Im\langle Cw,bw\rangle\le K C[w]+K_0\|w\|^2 .           \tag{3}
$$
把 $b$ 换为 $-b$，可改用相反方向的不等式。此处不需 $F$ 的双侧界，不要求 $b$ 已有任何全局算子域。在[高能复制](shape.md)中只用 (2)–(3)。

## 保持开集余量的平滑

取 $D=\Phi_{f_i}$。[二重交换子](../modular/shape.md#结论)给 $-\tfrac12[D,[D,C]]=\Gamma_i$，其中 $0\le\Gamma_i\le c_i^2$，$c_i=\|f_i'\|_\infty$，且 $\Gamma_i$ 和所有统计量交换。$D$ 在 $\mathcal D$ 有界。展开指数可得
$$
 \begin{aligned}
       \|e^{isD}w\|_{\mathcal D}&\le\|w\|_{\mathcal D}+|s|c_i\|w\|,\\
       \Re L(e^{-sD}w,e^{sD}w)&=L[w]-s^2\langle w,\Gamma_i w\rangle .
 \end{aligned}
$$
首行用能量的二次多项式和非负性。由 Fourier 积分，光滑紧支函数 $\chi(\Phi)$ 在 $\mathcal D$ 有界，又因 $b(Dv,w)=b(v,Dw)$ 有
$b(\chi v,w)=b(v,\overline\chi w)$。因此 $b$ 在支撑有正间距的两槽上为零。

第二行对 $\|e^{sD}e^{-tL}e^{-sD}u\|^2$ 作时间微分，给算子范数至多 $e^{s^2 c_i^2 t}$。在两端取 $D$ 谱投影并优化 $s$，由[热核的支撑结论](../action/radial.md#热核的支撑结论)，$\cos(t\sqrt L)$ 在第 $i$ 个统计量上的传播距离至多 $c_i|t|$。故偶 Schwartz 函数 $g$ 的 Fourier 变换若支在 $[-a,a]$，则 $g(\sqrt L)$ 将盒向各侧至多加宽 $ac_i$，像在 $\mathcal D_\infty$。取 $g(0)=1$，$g(\epsilon\sqrt L)$ 按谱演算在每个幂的图域强趋恒等，且扩大支撑量趋零。

## 只有一侧时的分块估计

取实光滑截止 $\chi(\Phi)$ 在 $V$ 邻域为一，支在略大的盒内，预留两层正余量。对 $v\in\mathcal D$ 暂把它换成 $\chi v$，这不变 $b(v,w)$，且只将 $\|v\|$ 乘一个有界因子。以下将两槽分别作分解，仍写作 $v,w$。

取实偶 Schwartz 函数 $g$，Fourier 变换光滑且支撑充分小，$g(0)=1,\ g''(0)=0$，用两种伸缩的线性组合可得。令
$$
    \theta(s)=g(s)-g(2s),\qquad T_0=g(\sqrt L),\qquad
             T_j=\theta(2^{-j}\sqrt L)\quad(j\ge1).
$$
$\theta(s)=O(s^4)$，$\theta(s)/s^2$ 仍为 Fourier 变换紧支的偶 Schwartz 函数，因可在 Fourier 侧对 $\widehat\theta$ 积分两次，用零阶与一阶矩为零恢复紧支。于是各 $u_j=T_j u$ 以及 $L^{-1}u_j$（后者只取 $j\ge1$）都在 $\mathcal D_\infty$ 且传播范围能放在一层余量内。部分和为 $g(2^{-n}\sqrt L)u$，故 $\sum_j u_j=u$ 在 $\mathcal D$ 成立。

用记号
$$
    a_j(u)=\sum_{r=-2}^{3} 2^{-rj}\|L^{r/2}u_j\|,\qquad
    \sum_j 2^{2sj}a_j(u)^2\le c\|L^{s/2}u\|^2\qquad(s=0,1).
                                                                    \tag{4}
$$
不等式由谱演算直接看出，对 $\lambda=\sqrt L\ge1$，当 $j\ge1$ 时乘子除去 $\lambda^s$ 后为 $(2^{-j}\lambda)^{r-s}\theta(2^{-j}\lambda)$，在零点至少一阶消失，在无穷远快速下降。$j=0$ 单列用 $g$。

由 $|b[u]|\le\|u\|\sqrt{C[u]}$，极化后将两输入分别乘 $t,t^{-1}$ 再优化，得
$$
     |b(u,z)|\lesssim\|u\|_{\mathcal D}\|z\|
                              +\|u\|\|z\|_{\mathcal D} .             \tag{5}
$$
这处理了 $j=k$。对于 $j>k$，在 (1) 的局部光滑域上用非负形式
$$
               N=K C+K_0 I-F .
$$
将 $u=L^{-1}v_j,\ z=w_k$ 代入，(5) 给
$$
 \begin{aligned}
       N[u]&\lesssim 2^{-j}a_j(v)^2,\\
       N[z]&\lesssim 2^{3k}a_k(w)^2 .
 \end{aligned}
$$
确实 $|F[u]|\le2|b(u,Lu)|$，而 $\|u\|,\|u\|_{\mathcal D},\|Lu\|,\|Lu\|_{\mathcal D}$ 分别至多 $a_j(v)$ 乘 $2^{-2j},2^{-j},1,2^j$。第二行同样。对 $N$ 用 Cauchy 不等式，再加回 $K C+K_0 I$，即有
$$
            |F(u,z)|\lesssim
              (2^{-j/2+3k/2}+2^{k-j})a_j(v)a_k(w) .
$$
按交换子定义，$b(v_j,w_k)$ 的模至多为上式加 $|b(u,Lz)|$，后者由 (5) 至多为常数乘 $(2^{2k-j}+2^{3k-2j})a_j(v)a_k(w)$。因此
$$
          |b(v_j,w_k)|\lesssim
                  2^{\min(j,k)}2^{-|j-k|/2}a_j(v)a_k(w) .          \tag{6}
$$
$j<k$ 用伴随。把 $2^{\min(j,k)}$ 放大为 $2^k$，由可和卷积核及 (4)，求和即得 $|b(v,w)|\le c_V\|v\|\|w\|_{\mathcal D}$。

## 局部算子和二阶图域

由表示定理得到 (2)。支撑结论由局部性给出，确实可令 $\chi$ 支撑的盒依次缩向 $V$，得 $\chi bw=bw$。同理对任意更小的统计量支撑，算子表示也不扩大支撑。

若 $w\in\operatorname{Dom}C$ 支在 $V$，以 $w_\epsilon=g(\epsilon\sqrt L)w$ 在该算子图域逼近。用一个稍大的固定闭盒套用 (2)，知 $bw_\epsilon\to bw$。在 $\mathcal D_\infty$ 上按 (2) 有 $F[w_\epsilon]=2\Im\langle Cw_\epsilon,bw_\epsilon\rangle$，于是 (1) 给 (3)。
