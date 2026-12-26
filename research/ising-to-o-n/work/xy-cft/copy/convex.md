# 固定一段热流给小半径对数凸性

**条件定理，研究推导待复核。** 三维自由零场 XY 在 $\beta_\chi$ 取 [W](../normalization.md)。在[外楔交的质量空间](../atlas/causal.md)写
$$
 \begin{gathered}
       H=\mathsf M^2/4,\quad Q=R^2,\quad R=\widehat R,\quad
                K=H+Q,\quad d=\Delta-1/2\in(0,1/4),\\
       E=\operatorname{Dom}\sqrt H,\quad
       V=E\cap\operatorname{Dom}R,\quad
       L=i[Q,H],\quad g=e^{-H}\gamma.
 \end{gathered}
$$
$K$ 为形式和，$L$ 为 $V$ 上的 Hermitian 形式，$\gamma$ 是[第一磁分量的原点迹](oscillator.md)。$S_x$ 为物理伸缩，$S_x^* H S_x=e^{-2x}H,\ S_x^* Q S_x=e^{2x} Q$。取[正向终点](../weakform/outward.md)的非负扩展实数
$$
  D_T[g]=\frac1{4\pi}\int_\mathbb R
       \|(F_{iu}(T)-F_{-iu}(T))g\|^2 \frac{du}{u^2},
 \qquad
  F_{iu}(T)=e^{-ie^{-T}Q/u}e^{-iu(e^T-1)H}e^{iQ/u}.
$$

## 无损指数判据

以下任一条推出全阶磁共形。

* 长时只需指数上界
$$
      \boxed{\qquad \limsup_{T\to\infty}
          T^{-1}\log(2+D_T[g])\le 1-2d .\qquad}                     \tag{1}
$$
* 或者有任一 $T>0$ 满足 $D_T[g]<\infty$，并有
$$
       \boxed{\qquad
          \liminf_{x\to\infty}x^{-1}
                \log\big(1+e^{dx}\|e^{-e^{2x}Q}g\|\big)=0 .
                    \qquad}                                        \tag{2}
$$

两条都没有压强、角向算子域或外加曲率条件。(1) 允许临界权下任意次指数额外增长。尚未从 W 得到 (1) 或第二条。

由[轨道积分](../modulus/one.md#从热终点取出一条轨道)，$D_T[g]$ 随 $T$ 不减，若在给定 $T$ 有限，就有原空间连续的 $z\in L^2([0,T];V)$，满足
$$
       z(0)=g,\quad
       \partial_s\langle v,z(s)\rangle=iL(v,z(s))\quad(v\in V),
       \qquad D_t[g]=\int_0^t e^s H[z(s)]\,ds\quad(0\le t\le T).
                                                                    \tag{3}
$$
其半径谱测度是 $g$ 的半径谱测度按 $r\mapsto e^s r$ 推出。若有 (1)，由唯一性得整条轨道，且对 $0<h<d$，按分部积分有 $\int_0^\infty e^{2hs}H[z(s)]\,ds<\infty$。由[略低门槛的小半径估计 (2)](low.md#小半径估计)，
$\|e^{-e^{2x}Q}g\|\le C_h e^{-hx}$ 于 $x\ge0$，故 (2) 成立。以下只用第二条。实际只用 (3) 中前两项和 (2)，半径谱的推出由[流动截断](../weakform/outward.md#流动截断的配对)得到。

## 指数小的热方程误差

记
$$
       f_x=e^{dx}S_x g,\qquad w_x=e^{-Q} f_x,\qquad
       N(x)=\|w_x\|=e^{dx}\|e^{-e^{2x}Q}g\|.
$$
固定 $x\ge0$，在 $0\le s\le T$ 取
$$
    F(s)=e^{d(x+s)} S_x z(s),\qquad W(s)=e^{-Q} F(s).
$$
有 $W(0)=w_x$，由 (3) 的半径谱公式得 $\|W(s)\|=N(x+s)$。注意这里无须在全空间构造角向等距半群。

对 $v,y\in V$ 有
$$
        iL(e^{-Q}v,y)=H(e^{-Q}v,y)-K(v,e^{-Q}y).
$$
这是[相位二次式的延拓](single.md#将第一槽放到全域)取参数 $-i$。先在两槽有界半径上将实轴恒等式
$H(v,e^{-iuQ}y)=(H+uL+u^2Q)(e^{iuQ}v,y)$
延拓，再由截断的图稠密性及高斯乘子界得到全域式。因 $S_x$ 保持 $L$，(3) 给
$$
   \partial_s W=(d-K)W+\mathcal E(s),\qquad
   \mathcal E(s)(v)=H(e^{-Q}v,F(s)),\qquad
   \|\mathcal E\|_{L^2([0,T];V^*)}
                   \le C_T e^{-(1-d)x}.                            \tag{4}
$$
末项用 $H[F(s)]=e^{-2(1-d)x+2ds}H[z(s)]$。常数允许依赖这段轨道。$W\in L^2([0,T];V)$，弱导数按 $V^*$ 读。减去无误差热轨道 $e^{(d-K)s}w_x$，与差向量配对，取实部并用
$2|\mathcal E(s)(v)|\le \|\mathcal E(s)\|_{V^*}^2+\|v\|^2+K[v]$
及 Gronwall 不等式，得到
$$
         \big| N(x+s)-\|e^{(d-K)s}w_x\|\big|
                   \le C_T e^{-(1-d)x}\qquad(0\le s\le T).
                                                                    \tag{5}
$$

## 一列次指数增长就给一致有界

置 $\tau=T/2$，$P=e^{(d-K)\tau}$。由谱定理
$\|P w_x\|^2\le\|w_x\|\|P^2w_x\|$，故 (5) 给
$$
   N(x+\tau)\le
       \sqrt{N(x)\big(N(x+2\tau)+C_T e^{-(1-d)x}\big)}
                                   + C_T e^{-(1-d)x}.
$$
令 $p(x)=\log\max(1,N(x))$，右端内的两个 $N$ 先各以一为下界截断，得到
$$
       2p(x+\tau)\le p(x)+p(x+2\tau)+C'_T e^{-(1-d)x}.
$$
因此 $p(x)+A e^{-(1-d)x}$ 沿每条间距 $\tau$ 的非负格列是凸的，只需
$A(1-e^{-(1-d)\tau})^2\ge C'_T$。由谱演算 $e^{-dx}N(x)$ 不增，故 (2) 的趋零序列中每项向上移到任一这类格列后，$p(x)/x$ 仍趋零。凸函数沿格列若出现正差商，就不可能有这样的子列。故修正后各列不增，结合 $N$ 在 $[0,\tau]$ 有界，知
$$
                      \sup_{x\ge0} N(x)<\infty .                    \tag{6}
$$

由 (5) 还得
$$
       \|(1-P^2)w_x\|^2
          =N(x)^2-2 N(x+\tau)^2+N(x+2\tau)^2+O(e^{-(1-d)x}).
                                                                    \tag{7}
$$
这里交叉项为 $\langle w_x,P^2w_x\rangle=\|Pw_x\|^2$。在 $0\le x\le X$ 积分，右端由 (6) 和平移抵消一致有界。

## 物理伸缩的平均产生临界本征向量

由[半径切开式](harmonic.md#半径截断的基本式)，
$$
        H[w_x]=\Re\langle H f_x,e^{-2Q}f_x\rangle+ Q[w_x].
$$
而 $\|H f_x\|=e^{-(2-d)x}\|Hg\|$，$Q[w_x]\le C\|e^{-Q/2}f_x\|^2$，后一范数由 (6) 平移 $x$ 一个常数控制。故
$$
               \psi_X=X^{-1}\int_0^X w_x\,dx
$$
在 $V$ 有界。取 $X\to\infty$ 的弱收敛子列，记极限 $\psi$。由 (7) 知 $(1-P^2)\psi=0$，所以
$$
       K\psi=d\psi,\qquad
       \langle\gamma,\psi\rangle=\langle\gamma,g\rangle>0.           \tag{8}
$$
第二式因 $e^{-Q}\gamma=\gamma$、$S_x\gamma=e^{dx}\gamma$ 及 $\gamma\in E^*$ 在每个 $w_x$ 上成立。

对 $q>0$，令 $a_q=q^{-d/2}S_{-(\log q)/2}\psi$。按 $x$ 平移平均区间一个固定常数，用 (6) 吸收两端，得
$$
        a_q=\underset{X}{\operatorname{w-lim}}\,
                X^{-1}\int_0^X e^{-qQ} f_x\,dx,\qquad
             e^{-uQ}a_q=a_{q+u}\quad(u\ge0).                       \tag{9}
$$
弱极限沿同一子列。特别 $a_q=e^{(1-q)Q}\psi$，$Qa_q$ 在原空间内，由 (9) 先取 $q/2$ 即得。由 (8) 及物理伸缩
$$
              (H+q^2 Q)a_q=qd\,a_q .
$$
这是形式和的本征方程，因 $Q a_q$ 有限而半径截断在 $E$ 图稠密，也有 $a_q\in\operatorname{Dom}H$。于是
$$
             v_t=t^{-d}a_{1/t},\qquad
             \partial_t v_t=-H v_t,\qquad
             \|v_t\|=t^{-d/2}\|\psi\| .
$$
微分直接用 (9)。因此 $v_{t+s}=e^{-sH}v_t$。

## 磁迹的识别

在 $E^*$ 中 $v_t$ 有 $t\downarrow0$ 极限 $\gamma_0$。确实差的对偶范数平方等于
$$
       \int_0^\infty e^{-r}
           \|v_{t+r/2}-v_{t'+r/2}\|^2\,dr ,
$$
受可积的 $C e^{-r}r^{-d}$ 控制。于是 $v_t=e^{-tH}\gamma_0$。由 (9) 及伸缩定义，
$$
     e^{-uQ}v_t=(1+ut)^{-d}v_{t/(1+ut)},\qquad
     S_x v_t=e^{dx}v_{e^{2x}t}.
$$
故 $\gamma_0$ 同样满足原点支撑与 $d$ 齐性。以它读出 $\psi_X$，在每个 $w_x$ 上值恒为 $\langle\gamma_0,g\rangle$。再由 (8) 得
$$
  \langle\gamma_0,e^{-H}\gamma_0\rangle
   =\langle\gamma_0,\psi\rangle
   =\langle\gamma_0,g\rangle
   =\overline{\langle\gamma,\psi\rangle}
   =\langle\gamma,e^{-H}\gamma\rangle .
$$
故 $e^{-H/2}(\gamma_0-\gamma)=0$，即 $\gamma_0=\gamma$。特别 $g=\psi$。由 (9)，
$\|e^{-uQ}g\|^2=(1+u)^{-d}\|g\|^2$，二次矩在[一次半径谱序](../atlas/causal.md)取等，遂由[高斯取等的共形推论](oscillator.md)得证。
