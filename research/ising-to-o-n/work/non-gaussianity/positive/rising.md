# 先用检测函数倾斜，再作有序耦合

**研究推导，待复核。** 在[有序耦合的选择界](../reconnect/ordered.md)中，对一族递增事件只假定总和有固定参数的双侧指数矩。另需检验一个高斯平滑以后的单调性条件。耦合的高侧先按检测函数重加权，使低侧的坏尾在每个事件的检测质量中只占固定小比例。高侧用一枚关于总和的条件指数矩限制。这给出选择界的一组充分条件，尚未在振幅窗的聚合报告上验证单调性。

## 一次检测

设 $\mu$ 为紧盒 $\mathcal X\subset\mathbb R^n$ 上的正关联律，次序按逐点大小。$A:\mathcal X\to\mathbb R^M$ 连续且各分量递增，记
$$
    S(x)=\frac{\sum_i A_i(x)-s_*}{\sqrt M},\qquad
    \mathbb E_\mu e^{c|S|}\le C_0 ,
$$
其中 $s_*$ 是常数，$c>0$。令 $U_i(x)=\phi_i(A_i(x))$，$\phi_i$ 递增、Lipschitz 常数至多一，且 $|\phi_i|\le L$。取 $X\sim\mu$，独立标准高斯 $G$，报告为
$$
                      V=\sqrt t\,U(X)+G .
$$
对递增事件 $E\subset\mathcal X$ 令 $p=\mu(E)>0$，写
$$
   f(v)=\Pr(E\mid V=v),\qquad Z(v)=\log\mathbb E[e^{cS}\mid V=v].
$$
用高斯密度定义连续版本。给 $B\ge1$，令 $r>1$，$a\ge 4r$，定义
$$
       q=e^{-B},\qquad
       T(v)=\min(1,f(v)/q)^a\exp\{-a(Z(v)-2B)_+\},\qquad
       H=\mathbb E[f(V)T(V)] .
$$
取 $0\le\delta\le c/100$。要求对某个闭集 $\mathcal V\subset\mathbb R^M$，有
$$
\boxed{\quad
     T(v_x)e^{\delta S(x)}\le T(v_y)e^{\delta S(y)},\qquad
       x\le y,\qquad v_x=g+\sqrt t U(x),\quad v_y=g+\sqrt t U(y),
       \quad v_x,v_y\in\mathcal V .
       \quad}                                                       \tag{1}
$$
两端使用同一个 $g$，中间无需留在 $\mathcal V$。不限报告时可取全空间。

有常数 $C_1,C_2$ 只依赖于 $c,C_0$，使 $B\ge C_1$ 时，记
$$
          D=C_2 t L\sqrt M\, B,\qquad e=\Pr(V\notin\mathcal V)
$$
则
$$
   \boxed{\qquad
         H\le \big(C_2 p\,e^{C_2 B+rD}\big)^r
                       e^{B(r-1)}
                     + C_2 e^{-aB/2}+C_2\sqrt e .
               \qquad}                                             \tag{2}
$$

## 把检测纳入抽样

对每个 $g$ 取递增函数
$$
     J_g(x)=\max_{z\le x,\ v_z\in\mathcal V}
                             e^{\delta S(z)}T(v_z).
$$
空集时取零。由紧性及闭集条件，上式是上半连续的函数，特别是联合可测的。令
$$
     J(x)=\mathbb E_G J_G(x),\qquad W(x)=\mathbb E_G T(v_x),\qquad
                       H_*=\mathbb E_\mu \mathbf1_E J.
$$
有 $J_g(x)\le e^{\delta S(x)}$，由 (1) 在 $v_x\in\mathcal V$ 时取值恰为 $e^{\delta S(x)}T(v_x)$。从而
$$
   \mathbb E_\mu |J-e^{\delta S}W|\le C_0^{1/2}\sqrt e,\qquad
                H\le C_0 H_*+ e.                                   \tag{3}
$$
第二式是先在 $\mathcal V$ 外付 $e$，再对递增的 $\mathbf1_E J$ 和递减的 $e^{-\delta S}$ 用反关联。

当 $H_*>0$ 时取
$$
                      d\nu=H_*^{-1}\mathbf1_E J\,d\mu .
$$
由正关联，$\nu$ 随机占优于 $\mu$，取一份 $X^+\sim\nu$、$X^0\sim\mu$、$X^+\ge X^0$ 的耦合，存在性同[有序耦合](../reconnect/ordered.md#一次选择)。因此在这份检测权下，
$$
                 \Pr(S(X^0)<-b)\le C_0e^{-cb}.
$$
下文取 $b=20 B/c$。这里没有把 $\mu(\cdot\mid E)$ 当成正关联律，也没有假设任一对有序耦合自身正关联。

### 高侧的总和

由 (3) 以及给定 $V$ 再作条件期望，
$$
    \mathbb E_\mu[\mathbf1_E J\,\mathbf1_{\{S>b\}}]
       \le C_0^{1/2}\sqrt e+
             e^{-(c-\delta)b}\,\mathbb E[e^{Z(V)}T(V)] .
$$
在 $Z>3B$ 时，$e^Z T\le e^{3B-aB}$。在 $Z\le3B$ 而 $f<e^{-2B}$ 时仍有同一界。余下的 $e^Z T$ 至多为 $e^{5B} f T$。由 (3) 第二式可得
$$
        \mathbb E_\mu[\mathbf1_E J\,\mathbf1_{\{S>b\}}]
                  \le H_*/16 + C\big(e^{-aB}+\sqrt e\big)           \tag{4}
$$
当 $B$ 充分大时成立。以上两边的截断作用在同一个 $H_*$ 上。

### 两个分位数

若 $H_*\le C_3(e^{-aB}+\sqrt e)$，则由 (3) 已得 (2)，包括 $H_*=0$ 的情形。以下取 $C_3$ 足够大并假定相反的不等式。置 $W_0(x)=\mathbb E_G T(v_x)^{r/(r-1)}$。在耦合中以至少 $1/2$ 的概率同时有
$$
 \begin{aligned}
          S(X^0)&\ge-b,\qquad S(X^+)\le b,\\
          W(X^+)&\ge H_* e^{-\delta b}/(8p),\qquad
          W_0(X^0)\le 8\mathbb E_\mu W_0.
 \end{aligned}                                                      \tag{5}
$$
确实高低侧总和的例外各至多 $1/8$，由 (4) 和低尾界。最后一项用 Markov。对倒数第二项，连同 $S(X^+)\le b$ 的失败概率至多
$$
       H_*^{-1}
       \left[C_0^{1/2}\sqrt e+
                  \int_E e^{\delta b} H_* e^{-\delta b}/(8p)\,d\mu\right]
                 \le 1/8+C_0^{1/2}\sqrt e/H_* .
$$
将 $B,C_3$ 取得更大使总和低尾费用至多 $1/16$，即有 (5)。

在 (5) 中，取任一满足条件的取值对 $x^+,x^0$。位移逐项非负，每项至多 $2L$，故
$$
      t|U(x^+)-U(x^0)|^2
        \le 2t L\sqrt M \big(S(x^+)-S(x^0)\big)\le D .
$$
由 $a\ge r-1$，逐点有 $T^{1/(r-1)}\le f/q$，所以 $\mathbb E_\mu W_0\le H/q$。用高斯密度比的 $r$ 阶矩和 Hölder 得
$$
     W(x^+)\le e^{(r-1)D/2} W_0(x^0)^{1-1/r}
              \le e^{(r-1)D/2}(8H/q)^{1-1/r}.
$$
连同 (3)、(5) 有 $H\le C p e^{\delta b+rD/2}(H/q)^{1-1/r}+e$。若 $H>2e$ 可吸收末项并取 $r$ 次方，得到 (2)。若 $H\le2e$ 可直接结束。

## 只检验两个报告端点

写 $m(v)=\mathbb E[U\mid V=v]$，$m_E(v)=\mathbb E[U\mid V=v,E]$，另以 $m_c(v)$ 表在后验上乘 $e^{cS}$ 再归一的 $U$ 均值。若在 $\mathcal V$ 的任两个可比值 $v\le v'$ 上逐项有
$$
   m_E(v)-m(v')\ge-\epsilon_1,\qquad
                    m_c(v')-m(v)\le\epsilon_2 ,
$$
则 (1) 可取
$$
                  \delta=a t\sqrt M\,(\epsilon_1+\epsilon_2),       \tag{6}
$$
前提是它不超过 $c/100$。事实上对任意固定非负非零权 $D$，
$$
       v\longmapsto
       \log\mathbb E_\mu[D\exp(\sqrt t\,v\cdot U-t|U|^2/2)]
$$
为凸，梯度为 $\sqrt t$ 乘相应后验均值。分别用两端支撑平面，得到
$$
 \begin{aligned}
       \log f(v')-\log f(v)&\ge-\sqrt t\,\epsilon_1 |v'-v|_1 ,\\
       Z(v')-Z(v)&\le \sqrt t\,\epsilon_2 |v'-v|_1 .
 \end{aligned}
$$
以 $v_x\le v_y$ 代入，有 $|v_y-v_x|_1\le\sqrt{tM}(S(y)-S(x))$，故 (6) 足够。也可直接验证这两个差分条件。特别若 $f$ 递增可取 $\epsilon_1=0$。上述条件在 $\mathcal V$ 上检验，不要求沿整条线段逐点验证。

## 一族事件的选择

令 $h\downarrow0$，$K=\lceil h^{-\xi}\rceil$，$M\asymp h^{-2}$。对至多 $(C M)^K$ 个事件同时使用 (1)，设
$$
       p\le e^{-K^{1-\zeta}},\quad
       t\sqrt M\le K^\zeta,\quad L\le K^\zeta,\qquad
                      e\le e^{-K^{1+\zeta}}
$$
对某个 $0<\zeta<1/20$ 一致成立。允许各事件使用自己的 $\mathcal V$。取
$$
        B=K^{1-8\zeta},\qquad a=K^{10\zeta},\qquad r=K^{2\zeta}.
$$
则 $rD=O(K^{1-4\zeta})$，(2) 给 $H\le C e^{-c' K^{1+\zeta}}$。在 $Z(V)\le2B$ 且 $f(V)\ge e^{-B}$ 时，$T(V)=1$。同一报告的 $Z$ 与选择哪一枚事件无关，由 $\mathbb E e^Z\le C_0$ 只需一次高尾费用。因此
$$
       \boxed{\qquad
           \mathbb E\max_E\Pr(E\mid V)
                    \le e^{-B}+C_0 e^{-2B}
                               +(C M)^K C e^{-c'K^{1+\zeta}} .
                   \qquad}                                         \tag{7}
$$
若要用 (6)，$\epsilon_1+\epsilon_2\le K^{-12\zeta}$ 即够。遗漏报告的概率 $e$ 在本式中逐事件收费。

对[分离窗的浓缩](distant.md#间隔开的窗口)可预先取 $\xi>0$ 充分小，使确定窗口表的截断平均上偏具有所需先验概率。对[附加报告](probe.md)，本页还没有验证 (1) 或 (6)，也未给出任意既定实际报告历史下的先验尾界。特别是给出窗口聚合的高斯报告，在对数密度中产生 $-tU_i^2/2$，不能直接把振幅格条件用在该后验上。
