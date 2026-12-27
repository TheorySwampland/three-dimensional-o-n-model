# 实角导数与倒根在短区间内的质量

**研究推导，待复核。** 仍用[两份三比一亏损](bilateral.md#结论)的设定、记号。任意零场铁磁有限球面图，$N\ge2$，非负窗 $f,w$，$L=G(f,w)>0$。写
$$
 \begin{gathered}
    \Psi(u)=Z(uf/L,w)= e^{a u}\prod_i(1+\gamma_i u),\quad
    a\ge0,\quad a+\sum_i\gamma_i=1,\qquad
    m=M/L^2=\sum_i\gamma_i^2,\quad \omega=\max_i\gamma_i,\\
    \epsilon=\sqrt{P_*}=\sqrt{R_f R_w}/L^2,\qquad
               \mathcal D=s\partial_s .
 \end{gathered}
$$
允许对固定支撑取局部极限。以下常数为绝对常数。结论为
$$
 \boxed{\begin{aligned}
  \sum_{|\log(\gamma_i/b)|\le d}\gamma_i
          &\le C\left(d+\frac{\epsilon}{b\, d^2}\right)
                         &&(0<b,d\le1),\\
     \mathcal D^4\log\Psi(s)&\ge -C s^2\epsilon
                         &&(s>0).
 \end{aligned}}                                                      \tag{1}
$$
第一行在 $\epsilon=o(b)$ 时控制相对宽度趋零的短带。第二行约束全部正强度上的谱形，其[高荷后果](charge.md)可直接用在正源系数上。

## 两窗的实角导数

$m=0$ 时直接成立。否则由[斜率界](../frame/slope.md#结论)有 $\epsilon>0$。每次先固定 $s>0$，将两窗乘以合适的正数，使
$$
       L=1,\qquad R_f=\epsilon/s,\qquad R_w=s\epsilon .
$$
不改 $\Psi,m,\epsilon$。在此单位写
$$
  P(u,v)=Z(w+u f,w+v f)/Z(w,w),\quad
  D_s(\theta)=\log P(s,s)-\log P(s e^{\mathrm i\theta},s e^{-\mathrm i\theta}).
$$
则 $0\le\theta<\pi$ 时
$$
 \boxed{\quad
   \left|D_s'(\theta)+2\partial_\theta\log|\Psi(s e^{\mathrm i\theta})|\right|
       \le C s^2\epsilon\cos^{-3}(\theta/2).
       \quad}                                                       \tag{2}
$$
并且 $|x|\le1/4$ 的复盘内，
$$
 \left|\partial_x\left[
       \log P(s e^x,s e^{-x})-\log\Psi(s e^x)-\log\Psi(s e^{-x})
                          \right]\right|\le C s^2\epsilon .           \tag{3}
$$

用[两源行列式逼近](aperture.md#在两个正实点读出矩阵代价)，下文 $o(1)$ 均指固定图和 $s$ 后的逼近误差。记矩阵 $B,C$ 的特征值为 $b_i,c_i$，相应单位正交基为 $e_i,g_i$。由[反号腿二阶差分 (4)](bilateral.md#反号腿的差分)在 $t=s$ 及交换两类源后有
$$
  \sum_i \frac{s b_i}{(1+s b_i)^2}\|A^\top e_i\|^2
       +\sum_i \frac{s c_i}{(1+s c_i)^2}\|A g_i\|^2
              \lesssim R_w/s+sR_f+o(1)=2\epsilon+o(1).              \tag{4}
$$
取 $u=s e^x,v=s e^{-x}$。对角相似变换给出
$$
 R=\begin{pmatrix}D_u&-s A\\ s A^\top&D_v\end{pmatrix},
 \qquad D_u=I+u B,\quad D_v=I+v C,\qquad P(u,v)=\det R
$$
在该逼近上的表示。若 $x=\mathrm i\theta$，在 $R$ 两侧均乘以 $\operatorname{diag}(e^{-\mathrm i\theta/4}I,e^{\mathrm i\theta/4}I)$，所得矩阵的 Hermite 实部为
$$
   h\operatorname{diag}(I+s B,I+s C),\qquad h=\cos(\theta/2).
$$
故 $\|R^{-1}\|\le h^{-1}$，$|1+u b_i|\ge h(1+s b_i)$，另一块相同。若 $|x|\le1/4$，直接取实部可用同样各界，令 $h=1/2$。

对 $\log\det R$ 求 $x$ 导数，得到
$\operatorname{tr}[u B(R^{-1})_{11}]-\operatorname{tr}[v C(R^{-1})_{22}]$。
精确恒等式
$$
         (R^{-1})_{11}-D_u^{-1}
                =-s^2 D_u^{-1}A(R^{-1})_{22} A^\top D_u^{-1}
$$
及另一块的同式说明，若用两个单块逆代替，则导数误差至多为 (4) 左侧乘 $C s^2 h^{-3}$。

对单块再用[有背景时逐根不增](resonance.md#从有背景的一侧根换回原根)，按序有 $b_i\le\gamma_i^{(n)}$ 且 $\sum_i(\gamma_i^{(n)}-b_i)\le R_w+o(1)$，这里 $\gamma_i^{(n)}$ 为 $\Psi$ 在该逼近中的倒根。交换两类源同理。由
$$
       \left|\frac{u b_i}{1+u b_i}
            -\frac{u\gamma_i^{(n)}}{1+u\gamma_i^{(n)}}\right|
                       \le C s h^{-2}(\gamma_i^{(n)}-b_i)
$$
得相应误差 $\le C s^2 h^{-2}\epsilon+o(1)$。两类源交换后若用不同的逼近单窗，极限仍为同一个 $\Psi$。各实际配分在所取实角处为正，复盘上非零由 Hurwitz 和实点值获知。取极限即得 (2)–(3)。整个比较没有对 $V_f$ 或 $V_w$ 设上界。

## 在两个角端读谱

取 $s=1/b$，$\theta=\pi-d$。由[实角导数上界 (3)](resonance.md#正角曲率始终至多两倍交叉强度)，$D_s'(\theta)\le Cs$。而
$$
      -2\partial_\theta\log|\Psi(s e^{\mathrm i\theta})|
       =2 a s\sin\theta+\sum_i
        \frac{2s\gamma_i\sin\theta}{1+2s\gamma_i\cos\theta+s^2\gamma_i^2}.
$$
所有项同号，所取短带内每项 $\gtrsim1/d$。将 (2) 乘以 $b d$ 给 (1) 第一行。

由[实角的二次上界](../../../../phase-diagram/work/rootwave/phasefield.md#结论)，
$D_s(\theta)\le \theta^2 D_s''(0)/2$，故 $D_s^{(4)}(0)\le0$。对 (3) 用 Cauchy 估计读出三阶系数，给
$|-D_s^{(4)}(0)-2\mathcal D^4\log\Psi(s)|\le C s^2\epsilon$，证明第二行。

## 最大倒根与平方和

令 $F(x)=(1-4x+x^2)/(1+x)^4$，则
$$
  s^{-1}\mathcal D^4\log\Psi(s)=a+\sum_i\gamma_i F(s\gamma_i).
$$
在 $[0,1]$ 上 $F''(x)=6(1-x)(9-x)/(1+x)^6\ge0$。取 $\tau=(7-\sqrt{33})/2$，在 $[0,\tau]$ 用弦线上界，令 $s=\tau/\omega$。由 (1)，
$$
               m\le [1-F(\tau)]^{-1}\omega+C\epsilon .
                                                                    \tag{5}
$$
前一系数严格小于 $8/9$。更一般地，若 $m>0$ 且 $\epsilon/m\to0$，则概率表
$\mu=a\delta_0+\sum_i\gamma_i\delta_{\gamma_i/m}$ 的均值为一，故紧。由 (1) 每份弱极限在 $(0,\infty)$ 上对 $dx/x$ 有绝对常数界的密度。这里允许极限在零位有质量，也未断言一阶矩一致可积。
