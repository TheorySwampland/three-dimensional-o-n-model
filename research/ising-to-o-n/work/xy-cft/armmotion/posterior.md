# 无限外表的平均后验有相对一阶式

**原格与极限推导，待复核。** 取[真实匹配报告 (1)](../relative/matched.md#结果)的固定字母、相同邻域和实际访问。用**按盒折扣的平方根密度**作坐标。以下只在真实律族上比较两份输入，在各自的报告下对后验取平均。相对余项可以达到步长的任意固定小于二的幂。包括有界局部后验矩、条件熵、外表控制的平方根约化密度及其正则化热窗。不要求把一份输入的整个无限报告交给另一份输入求条件概率。

## 盒坐标

$X$ 是固定有界盒内的一份有限字母记录。$Y_n$ 是以该盒为中心、半宽 $r+n$ 的盒内逐层增加的报告，$n\ge0$。首先可取 $X$ 为固定格胞集合 $F\subset B_r$ 上的字母，$Y_n$ 为 $B_{r+n}\setminus F$ 上的全部字母。也可取 $X$ 为本地细字母或有界物理测试的有限私有输出，$Y_n$ 取同一份实际粗表。后一种情形在比较距离时也须把 $X$ 保留在联合律里。令 $q$ 表示所用律，记
$$
   p_n=q_{X,Y_n},\qquad z_n(q)=\sqrt{p_n},\qquad
   \pi_n=\pi_n^q=q(X\in\cdot\mid Y_n),\qquad
   \pi_\infty=\lim_n\pi_n .
$$
平方根向量取普通计数测度，$\pi_n$ 是有限维概率向量。对某个 $a>0$ 及所有所用的真实律，
$$
                 \|\pi_n-\pi_{n-1}\|_{L^2(q)}
                              \le C e^{-a n}\qquad(n\ge1).          \tag{1}
$$
事实上先把中心 $B_r$ 的额外已知表合入内端。给定完整报告环带，内端与再多一层报告的平均独立缺陷按[匹配分隔](../relative/matched.md#结果)指数小，再给定内端的一部分读数只付两倍，由向条件边缘积作两次三角比较即可。于是 $\pi_n-\pi_{n-1}$ 的一阶平均指数小，向量有界，缩小指数即得 (1)。若 $X$ 是当前表或上一层的有限组字母，而且只给定同表其余字母，则各分量有共同正下界 $\kappa^{|F|}$，因为生成这些字母时给定前一层后独立且每个概率至少 $\kappa$。对其它 $X$ 下面只在实际拥有光滑界时用到涉及分母的函数。

对 $0<\tau<a$ 设
$$
 \begin{aligned}
       \mathcal Z_\tau&=\left\{z:\|z\|_\tau^2
                         =\sum_{n\ge0}e^{-2\tau n}\|z_n\|_2^2<\infty\right\},\\
       h_n&=\|z_n(q')-z_n(q)\|_2,\qquad
       d=\|z(q')-z(q)\|_\tau .
 \end{aligned}
$$
对第一种读法，$z_n$ 就是整盒 $B_{r+n}$ 的平方根密度。若 $X$ 读固定细字母，$Y_n$ 是从细表由固定通道得到的粗表，则 $h_n$ 也由 $B_{b(r+n)+O(b)}$ 的细表 Hellinger 距离上盖，用私有处理收缩。允许中心附近只给部分粗表。此时可把 $d$ 用细表折扣 $\tau/b$ 的距离乘固定常数上盖。以下常数允许依赖固定的内盒。

## 可在两份实际律间直接使用的导数

取 $H$ 在所用概率向量及连线附近二次连续可微，函数及前两阶导数有界。可取有限维矩阵值。记
$$
       \mathcal H(q)=E_q H(\pi_\infty),\qquad
       \psi_n=H(\pi_n)+D H(\pi_n)(e_X-\pi_n),\qquad \psi_{-1}=0 ,
$$
$e_X$ 是实际结果的单位向量。定义作用在 $\mathcal Z_\tau$ 上的线性泛函
$$
              L_q(w)=2\sum_{n\ge0}
                          \langle z_n(q)(\psi_n-\psi_{n-1}),w_n\rangle .
                                                                    \tag{2}
$$
右边的内积逐层按计数测度取。则 $L_q$ 一致有界，且取 $\beta=(a-\tau)/(a+\tau)$，
$$
        \boxed{\begin{aligned}
         \|L_{q'}-L_q\|_{\mathcal Z_\tau^*}&\le C_\tau d^\beta,\\
         \big|\mathcal H(q')-\mathcal H(q)
                       -L_q(z(q')-z(q))\big|&\le C_\tau d^{1+\beta}.
         \end{aligned}}                                             \tag{3}
$$
特别 $\tau$ 可以先按所需误差选定，使 $1+\beta$ 任意接近二。这里给出的是实际集合上的相对展开，不给整个 Hilbert 开球上的解析延拓。$\psi_\infty$ 为一份有界标记，在各自的律下可用有限盒标记作二阶指数逼近。若两份律同时趋于相同 $q_*$，则式 (3) 亦给以 $L_{q_*}$ 为线性项的 $o(d)$ 余项。

### 两个有限盒公式

记 $\mathcal H_n(q)=E_q H(\pi_n)$。对同一个 $n$，有
$$
 \begin{aligned}
    E_q|\pi_n'-\pi_n|^2+E_{q'}|\pi_n'-\pi_n|^2&\le C h_n^2,\\
    \mathcal H_n(q')-\mathcal H_n(q)
         &=2\langle z_n(q)\psi_n,z_n(q')-z_n(q)\rangle+O(h_n^2).
 \end{aligned}                                                       \tag{4}
$$
对首式，在每个 $Y_n$ 结果上把两份平方根行向量 $u,v$ 分别归一为单位向量 $\widehat u,\widehat v$。由
$$
         \|u\|\|\widehat u-\widehat v\|\le2\|u-v\|
$$
及单位向量的逐项模平方差的一阶范数至多两倍向量差，求和即得；零行的单位向量可任取。对次式，$\mathcal H_n(q)=E_q\psi_n$，且
$$
 \mathcal H_n(q')-E_{q'}\psi_n
       =E_{q'}[H(\pi_n')-H(\pi_n)-D H(\pi_n)(\pi_n'-\pi_n)].
$$
右边为 $O(h_n^2)$。将 $p_n'-p_n$ 写成两倍平方根线性项加平方差即可。以上不使用最小报告概率。

对 $\mathcal H_{n-1}$ 也可以在第 $n$ 份联合律上展开，线性项用 $z_n(q)\psi_{n-1}$。因为 $h_{n-1}\le h_n$，两份相减的误差为 $O(h_n^2)$。另一方面后验是鞅，故
$$
 \begin{aligned}
  |\mathcal H_n(q)-\mathcal H_{n-1}(q)|
      &=\big|E_q[H(\pi_n)-H(\pi_{n-1})
                            -D H(\pi_{n-1})(\pi_n-\pi_{n-1})]\big|\\
      &\le C e^{-2an}\qquad(n\ge1).
 \end{aligned}                                                       \tag{5}
$$
这里是**平方尾**，仅估计 $H$ 的一阶变化会损失一个指数因子。由 (1) 及 $\psi$ 对概率向量的一致 Lipschitz 性，
$$
 \begin{aligned}
       w_n(q)&=2 z_n(q)(\psi_n-\psi_{n-1}),\\
       \|w_n(q)\|_2&\le C e^{-an},\qquad
       \|w_n(q')-w_n(q)\|_2\le C h_n .
 \end{aligned}                                                       \tag{6}
$$
最后一式用 (4) 首行，前一层的结果也允许看作第 $n$ 层函数。这就证明 (2) 是有界泛函。

### 相对求和

设 $0<d<1$，取 $l=\lfloor\log(1/d)/(a+\tau)\rfloor$。在 (6) 中对 $n\le l$ 用 $h_n\le d e^{\tau n}$，余下用绝对指数尾，得到
$$
   \sum_n e^{2\tau n}\|w_n(q')-w_n(q)\|_2^2
              \le C_\tau(d^2 e^{4\tau l}+e^{-2(a-\tau)l})
              \le C_\tau d^{2\beta}.
$$
故有 (3) 第一式。用 (4) 相减到第 $l$ 层，余下分别用 (5)、(6)，得到余量
$$
     C_\tau\big(d^2 e^{2\tau l}+e^{-2al}
                            +d e^{-(a-\tau)l}\big)
                  \le C_\tau d^{2a/(a+\tau)} .
$$
这正是 (3) 第二式。$d=0$ 或 $d\ge1$ 的情形按定义和统一界直接得到。

## 正则化热窗及其原格实现

取第一种读法，固定非空 $F$。对 $0<\lambda\le1$ 定义
$$
 \begin{aligned}
       \rho_q&=E_q\left[
                  (1-\lambda)|\sqrt{\pi_\infty}\rangle
                                  \langle\sqrt{\pi_\infty}|
                              +\lambda\,\operatorname{diag}\pi_\infty\right],\\
       \mathcal B_q(t;A,B)
           &=\operatorname{Tr}(\rho_q^{1/2-it} A\rho_q^{1/2+it} B).
 \end{aligned}
$$
$\pi_\infty$ 的各分量至少 $\kappa^{|F|}$。因此 $\rho_q$ 是 (3) 的特例，且 $\rho_q\ge\lambda\kappa^{|F|}I$。固定 $F,\lambda$ 后，有限矩阵的光滑复合以及紧 $t$ 区间内的任意固定阶 $t$ 导数仍有 (3)，导数用通常链式法则。包括把 $\mathcal B_q$ 当作有限矩阵、在一致正定时再取其逆。所有线性项都可用 (2) 的同一形式，只将 $\psi_n$ 乘上在共同基点取得的固定微分。

把 $\pi_\infty$ 换成 $\pi_n$ 时，第一项恰为报告 $p_n(X,Y_n)$ 平方根纯态在 $X$ 的约化密度乘 $1-\lambda$。第二项可由在另一侧按概率 $\lambda$ 改用一份直接复制 $X$ 的正交分支实现。这是实际字母律上的计算，不用在整格无限表上引入共同支配测度，也不用给原格真自旋作量子化的近似。由 (5) 有限盒逼近这些矩阵及热窗的误差为 $O(e^{-2an})$，达到所要求的相对阶只需确定的对数盒长。
