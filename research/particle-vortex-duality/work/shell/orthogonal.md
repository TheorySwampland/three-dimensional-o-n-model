# 一次正交场抽取，不付步数对数

**研究推导，待复核。** 用[正交场的实配对](../../../ising-to-o-n/work/xy-cft/arm/orthogonal.md)一次抽出一批普通桥，桥数随机。这给出[单窗的对数代价](logarithm.md#正下密度母步上的量级)的加强。在同一份实际余图上，保留一半柱曲率时可把方差压到 $T^{-(1-2\theta)}$，没有对数，且选路不要求先验知道各图上哪一枚普通直配有高概率。

## 抽取与角代价

取有限铁磁 XY，任意两组非负纵场 $u,v$，$h=u+v$。写 $X_i,Y_i$ 为第一、二分量，$K_h$ 为横向核，$T=K_h(u,v)$，$m_h=K_h h$。取 $w\ge0$，在作用量中另加 $Y_w$。所有新标签只能彼此直接相配，旧场标签仍全是第一色。按实际配对抽去全部含新标签的路，$N$ 为其条数，$p$ 为留下的振幅。对这份概率用 $\mathbb E_w$。$T^p,K_h^p$ 都读**只含旧场**的余图。令
$$
          L=h^{\mathsf T}K_{h+w}w\le m_h(w).
$$
这里 $K_{h+w}$ 用全部同向时的场，$L$ 是旧场和新场之间的对齐角曲率。则
$$
 \boxed{\quad
       0\le T-\mathbb E_w T^p\le \frac L4,\qquad
       \mathbb E_w K_h^p(w,w)=2\mathbb E_w N
                     =\langle Y_w\rangle_{X_h+Y_w}.
 \quad}                                                              \tag{1}
$$
并且对任意两枚非负权 $a,b$ 都有
$$
                  \mathbb E_w K_h^p(a,b)\ge K_{h+w}(a,b).           \tag{2}
$$
这里未逐图比较 $K_h^p,K_h$。若还要高概率，记 $d(t)$ 为[旧端角压强的损失](cost.md)，则
$$
           \mathbb E_w e^{d(t)}
                    \le \exp(2\log(2)\,L)\qquad(0\le t\le1).        \tag{3}
$$

给定 $N=n$，取 $n$ 次以 $w,w$ 为端权的**未归一**横向路抽取，每次扣除实际时间，再对整份有序表归一。令这份未归一路总质量为 $A_n$。由[指定配偶 (3)](erase.md#只按各窗的抽取次数求和)，有
$$
       A_n=\frac{\langle Y_w^{2n}\rangle_h}{(2n-1)!!},\qquad
       B:=\langle e^{Y_w}\rangle_h
                   =\sum_{n\ge0}\frac{A_n}{2^n n!}.
$$
条数的概率正是右边各项除以 $B$。把 $K_h^p(w,w)$ 在第 $n$ 项抽取后再读，$A_n$ 换成 $A_{n+1}$，给 (1) 的等式。也可把 $w$ 乘一个系数求导。

对原背景场下的一条指定 $a\to b$ 路，其余振幅记为 $q$，$F_q(c)$ 为在此图上 $h,w$ 间夹角余弦 $c$ 的配分，$F=F_1$，$Z_q$ 为只含 $h$ 的配分。先抽它再抽新标签路，给出
$$
          \mathbb E_w K_h^p(a,b)
             =\int \frac{F_q(0)/Z_q}{F(0)/Z_1}\,d\mu_{ab,h}(q).
$$
由[实相位单调性](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)，$F_q(1)/F_q(0)\le F(1)/F(0)$。故可将两个零同时换为一得到下界，余下恰是同向场下的实际路。这证明 (2)。取 $a=u,b=v$，再用[新增标签的最优速度 (4)](../../../ising-to-o-n/work/lee/phase/rayleigh.md#标签相位与重定向)，得到 (1) 的上界，因为两臂响应和为 $L$。左端非负是旧柱曲率的逐图单调性。

为证 (3)，令 $v$ 相对 $u$ 转过角 $\varphi=\arccos(1-t)$。保持新场仍在第二轴上，三种端点两两内积非负。只保留新标签彼此相配的项，故
$$
       \mathbb E_w e^{d(t)}
          \le \frac{Z(u_0,v_\varphi,w_{\pi/2})/Z(u_0,v_\varphi)}
                         {F(0)/Z_1}
          \le \frac{F(1)}{F(0)} .
$$
末步是把 $w$ 从零增到所给强度时，[相位比较 (1)](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)对两种角表作比较。由[两源角压强 (1)](../../../ising-to-o-n/work/lee/phase/angle.md#相对转角的零点)即得 (3)。

## 单窗的临界结果

假设非负 $f$ 在撤场后有 $\|Y_f\|_{2n,0}\le C n^\theta$，$0<\theta<1/2$。置 $\delta=1-2\theta$、$b=\delta/(1-\theta)$。令 $w=t f$，$t\ge1$。则
$$
 \boxed{\qquad
     \mathbb E_w K_h^p(f,f)\lesssim t^{-b},\qquad
      \Pr_w(N>A t^{1/(1-\theta)})\le e^{-c A t^{1/(1-\theta)}}
                              \quad(A\ge C_1).
 \qquad}                                                            \tag{4}
$$
事实上 $P(t)=\log\langle e^{tY_f}\rangle_h\le C t^{1/(1-\theta)}$，由逐路撤场及矩界。故 $tP'(t)\le P(2t)$，再用 (1)。条数的指数矩 $\mathbb E_w e^N=\exp(P(\sqrt e\, t)-P(t))$ 给第二式。

在三维临界[正下密度母步](mother.md)取 $f$ 为整张中面的均匀概率除以 $a_R$，$T=T_R\ge1$。取该文 $\theta<1/2$，则 $m_h(f)\lesssim T^\theta$。固定 $c_0>0$ 充分小，取 $t=c_0 T^{1-\theta}$。有固定 $C_2$ 使
$$
 \boxed{\quad
       \Pr_w\left\{T^p\ge T/2,\quad
          K_h^p(f,f)\le C_2 T^{-\delta},\quad N\le C_2 T\right\}
                  \ge1/2 .
 \quad}                                                              \tag{5}
$$
大 $T$ 由 (1)、(4) 和 Markov。小 $T$ 可用 (1) 及未删图的方差界统一调大常数。也可取 $t=o(T^{1-\theta})$，只要 $t\to\infty$ 即有 $T^p/T\to1$、$K_h^p(f,f)\to0$ 和 $N/T\to0$，均依概率。没有同时要求一列上的全格距磁极限。

## 逐块抽取

同[磁化半径的多窗](erase.md#磁化半径上的多窗)，假设全格距磁极限，$w_0=W_R\asymp a_s$。对中面上的 $m$ 枚边长 $s$ 方块，将各自的均匀概率除以 $a_s$，得到 $f_i$。取共同的 $\theta<1/2$，仍写 $b=(1-2\theta)/(1-\theta)$。对任意 $t\ge1$，存在一个有限随机抽取，最终留下同一份 $p$，有
$$
 \boxed{\begin{aligned}
      \mathbb E(T-T^p)&\lesssim m t,\qquad
           \mathbb E N_{\rm tot}\lesssim m t^{1/(1-\theta)},\\
      \max_i\{G_0^p(f_i,f_i)+m_{p,h}(f_i)^2\}
            &\lesssim t^{-b\alpha/(2+\alpha)}+s^{-\alpha}
                           \quad\text{逐份},\qquad
                         0<\alpha<D_2-2\Delta .
 \end{aligned}}                                                      \tag{6}
$$
$G_0^p$ 为撤场复二点。只须对各窗口依次在当前图用正交场 $t f_i$，直到该窗口的 $K_h^p(f_i,f_i)\le C_3 t^{-b}$。由逐项恢复原图的撤场矩上界及 (4)，每次条件成功率至少一半。又 $m_{p,h}(f_i)\le C$，故每个窗口在角损失和桥条数上的平均费用由 (1)、(4) 给出。前面已处理过的窗口用[分块及同号小量 (5)](erase.md#磁化半径上的多窗)，所得撤场核和纵向磁化均随进一步削弱不增。于是无需再回头检查它们的横向核。

因此只求保留固定比例曲率时，在 $T/m$ 充分大可直接取 $t=c_4T/m$，固定 $c_4>0$ 充分小。这给(6)中 $(m/T)^{b\alpha/(2+\alpha)}$ 的幂，另加格距项。强度增大时允许使用更多实际路。若还要路数为 $o(T)$，可改取 $t=o((T/m)^{1-\theta})$。
