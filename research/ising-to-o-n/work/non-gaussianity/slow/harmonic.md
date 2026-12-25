# 在报告中逐次把四轴的角荷送到另一侧

**研究推导，待复核。** 对[有噪声的过去](compressed.md)可以不用给出未来真振幅。代价是未来侧要取球谐分量，传到报告侧的标签数也会增长。下面给出任意有限图上的递进及阶乘。没有对最高荷项给出格距一致估计，也没有把这一项当成一般交叠的上界。

## 选定四根轴

设 $N=d+e$，分块 $A,B$ 均至少有两根实轴。$q=|s^A|^2-d/N$。从 $A$ 选两轴，组成复坐标 $a=s^1+\mathrm i s^2$，从 $B$ 取另外两轴组成 $b=s^3+\mathrm i s^4$。用单位球面坐标，不乘额外系数。逐点定义
$$
                     Q=|a|^2-|b|^2,\qquad T=2ab .
$$
$Q^2+|T|^2=(|a|^2+|b|^2)^2$。令 $L$ 是将下面的导数同时作用于整张表的向量场，
$$
       L\bar a=-b,\qquad L\bar b=a,\qquad La=Lb=0,
$$
其它轴不动。它是整体转动生成元的复线性组合，因为保持四个实坐标平方和的这份线性作用对应复反对称矩阵。于是对任意原图整体转动不变律 $\mu$，有 $\int LF\,d\mu=0$。直接算得
$$
             LQ=-T,\qquad L\bar T=2Q,\qquad LT=0,\qquad
                             Lq=-T/2 .                               \tag{1}
$$

$P,S$ 为任意有限维确定实线性映射，允许支撑重叠。置
$$
               U=PQ,\quad V=PT,\qquad X=S q,\quad Z=S T.
$$
报告 $dY_t=X\,dt+dB_t$，其中 $B$ 是独立标准布朗运动。写 $\pi_t$ 表给定报告到 $t$ 的后验。以下不限制剂量。

## 角荷阶数与导数

取任意整数 $l\ge1$，多项式参数用 $z$。对 $0\le k\le l$ 取
$$
        H_k=\binom{2l}{l-k}^{-1/2}
                 [z^{l-k}]\big(\bar V+2z U-z^2 V\big)^{\otimes l}.
$$
每项的 $\bar V$ 数目比 $V$ 多 $k$。单改第一对轴的相位 $a\mapsto e^{\mathrm i\theta}a$ 就给出因子 $e^{-\mathrm i k\theta}$。特别 $H_l=\bar V^{\otimes l}$，而 $H_0$ 除 $U^{\otimes l}$ 项以外还含各取相同数目 $V,\bar V$ 的项。这是三维实向量 $(Q,\operatorname{Re}T,\operatorname{Im}T)$ 的球谐分量。确实括号中的线性型对三维欧氏双线性内积为零模，系数向量为 $(2z,1-z^2,-\mathrm i(1+z^2))$，故任意两槽缩迹为零。

定义 Hilbert–Schmidt 平方
$$
        M_k(t)=\pi_t[H_k\otimes Z^{\otimes k}],\qquad
                          f_k(t)=\mathbb E\|M_k(t)\|^2.
$$
则有精确式和微分界
$$
 \boxed{\begin{aligned}
  \sqrt{(l-k)(l+k+1)}\,f_k(t)
          &=\frac t2\,\mathbb E
                   \langle M_{k+1}(t),\nabla_y M_k(t)\rangle,\\
       (l-k)(l+k+1) f_k(t)^2
          &\le\frac{t^2}4 f_{k+1}(t)\, f'_k(t)
                               &&(0\le k<l).
 \end{aligned}}                                                       \tag{2}
$$
这里把 $M_k$ 写成 $Y_t=y$ 的函数对 $y$ 求导，导数槽放在最后。内积共轭第二份表。

由 (1) 知 $L$ 在括号及其张量幂上等于对 $z$ 求导，所以
$$
              L H_{k+1}=\sqrt{(l-k)(l+k+1)} H_k .
$$
取 $Y_t=tX+\sqrt t\,G$，$G$ 为独立标准高斯。固定 $G$ 对
$\langle H_{k+1}\otimes Z^{\otimes k},M_k(t,Y_t)\rangle$
作 $L$ 的整体转动分部。由 $LZ=0$，已经送到报告侧的各枚 $Z$ 不再产生导数；$LY_t=-tZ/2$ 只新添同号的一枚。给定报告就得到 (2) 首行。

每份 $M_k$ 均为观察鞅，扩散系数正是 $\nabla_y M_k$，由后验密度正比于 $\exp(y\cdot X-t|X|^2/2)$ 即得。固定有限问题中信号有界，所以 $f'_k(t)=\mathbb E\|\nabla_y M_k\|^2$，用 Cauchy 得第二行。全程可在已给出一份对这四根轴的整体转动保持不变的资料后使用，条件是布朗噪声仍独立。

## 加倍剂量和最高荷

对 $1\le r\le l,\ \tau>0$，由 (2) 有
$$
    \boxed{\quad
        f_0(\tau)\le
              \left(\frac{\tau r}2\right)^r
                    \frac{(l-r)!}{(l+r)!}\ f_r(2\tau) .
         \quad}                                                      \tag{3}
$$
确实取 $t_k^{-1}=\tau^{-1}(1-k/(2r))$，$0\le k\le r$。若 $f_k(t_k)>0$，由单调性及 (2)，$f_{k+1}(t_{k+1})>0$，并且
$$
      \frac1{f_k(t_k)}
           \ge \int_{t_k}^{t_{k+1}}\frac{f'_k(t)}{f_k(t)^2}dt
           \ge\frac{2(l-k)(l+k+1)}
                           {\tau r\, f_{k+1}(t_{k+1})}.
$$
从 $k=0$ 起相乘即得，$f_0(\tau)=0$ 时本来成立。特别有
$$
       \mathbb E\|\pi_\tau H_0\|^2
          \le\frac{(\tau l/2)^l}{(2l)!}
             \mathbb E\left\|\pi_{2\tau}[
                   \bar V^{\otimes l}\otimes Z^{\otimes l}]
                       \right\|^2 .
$$
最高荷项在 $Z$ 一侧全部同号，在 $\bar V$ 一侧也全部同号。给定报告以后仍保留各对轴的共同相位，所以仅包含其中一侧的任一非空子表的条件均值为零。这一事实不能单独控制整张表的范数。

## 原来两块的读数

若对两对轴的选择分别取均匀平均，记作横线，则
$$
             \overline Q=2\left(\frac{|s^A|^2}d-\frac{|s^B|^2}e\right)
                          =\frac{2N}{de}q .
$$
每种选择都用同一份观测 $X=S q$。在 $l=1$ 时 $H_0=\sqrt2 U$，所以直接有
$$
       \mathbb E\|\pi_\tau Pq\|^2
             \le\left(\frac{de}{2N}\right)^2\frac{\tau}{8}\,
                     \overline{\mathbb E\|\pi_{2\tau}
                                     [\bar V\otimes Z]\|^2}.
$$
这比[加倍条件核](compressed.md#一份加倍的观测)少了对 $U$ 的条件化，但只给一阶。

若能对每种选择的完整 $U$ 另证同一剂量下的原始交叠上界，并允许各取一份高概率子测度，则 $\pi_\tau$ 下把所有子测度的抽样事件取交即可用于原来的 $Pq$。具体地，取任意偶数 $p$，记交集权为 $h$。在给定报告后的两个独立样本下，不同选择 $\alpha,\beta$ 间有
$$
 \begin{aligned}
  \pi_\tau\pi'_\tau hh' |U_\alpha\cdot U'_\beta|^p
     &=\big\langle\pi_\tau(h U_\alpha^{\otimes p}),
                           \pi_\tau(h U_\beta^{\otimes p})\big\rangle\\
     &\le\|\pi_\tau(h U_\alpha^{\otimes p})\|\,
                              \|\pi_\tau(h U_\beta^{\otimes p})\| .
 \end{aligned}
$$
各范数平方是相同选择的非负交叠矩，缩小权以后只减。再在 $p$ 阶范数中用三角即可。这里未由 (3) 得到这种完整的交叠控制。除最高荷项外，$H_0$ 与 $U^{\otimes l}$ 的差及加筛选时的导数都还要处理。
