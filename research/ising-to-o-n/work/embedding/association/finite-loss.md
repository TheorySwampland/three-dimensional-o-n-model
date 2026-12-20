# 一根有限普通链的异根损失与跨壳比较

取三维零场最近邻铁磁 XY 自由态，$\beta_\chi\le\beta\le\beta_m$。沿用[异根损失](three-shell.md)的 $G,K,A,t,X,\tau$ 及一荷读数 $a_P$。令 $|x|=|x|_\infty$，$g(r)=G(re_1),\ A_r=A(re_1),\ t_r=A_r/g(r)$，并置
$$
              h_R(w)=\min(1,R/(1+|w|)).
$$
下述推导在中间所有尺度上都不要求 $X$ 有增长下界。

## 有限端

对任意 $i,j$ 和 $x\ne i$ 有
$$
 \boxed{\qquad
    G(x-i)\ \le\ a_{i+j-x}+C\sum_w G(w-x)a_{3w-i-j}.
 \qquad}                                                        \tag{1}
$$
在从 $i$ 至 $x$ 的普通有限链上沿时间读 $F_{j\infty}(q)=p_j\lambda_j(p)$，其中 $q_v=p_v^2=1-T_v$，$T_v$ 为到该时刻在 $v$ 的累计耗时。初值是一。末值的期望乘 $G(x-i)$ 至多为 $a_{i+j-x}$。确实先把另一条腿的远端取为有限点 $b$。在荷表 $i+j-x-b$ 中要求带标签的 $i$ 腿接 $x$，将这一根链连同时间抽出，贡献为
$$
                 G(x-i)\,\mathbb E_{ix}\big[p_jp_bG^p(j,b)\big].
$$
这是[按有限端切开](exact-cost.md#用一次切开插入第二根远腿)的同一个单纯形积分。此处 $i,j$ 可不同，故只取指定配对的贡献。除以 $G(b)$ 送远得所需上界。

损失在 $w$ 的贡献为
$$
     G(x-i)\mathbb E_{ix}\!\int
            {\bf1}_{I_s=w}\partial_{q_w}F_{j\infty}(q(s))\,ds
          =G(w-i)\mathbb E_{iw}
                      [F_{wx}(q)\partial_{q_w}F_{j\infty}(q)].
$$
用[时间切分](three-loss.md#按实际时间展开)及 $F_{wx}\le p_w G(w-x)$。余下的是[异根展开 (2)](three-shell.md#不同根的一次损失)把 $F_{w\infty}$ 放大至 $p_w$ 后所估计的量，至多 $C a_{3w-i-j}$。具体说，键导数先给余荷 $w+u-j-b$，$u\sim w$。补回一枚 $p_w$、与 $w\to i$ 合并并移荷后得 $3w-i-j-b$。若 $w=j$，端点导数另给 $G(j-i)\mathbb E_{ij}\lambda_j(p)/2\le C A(j-i)$，也是所需的读数。$w=i$ 用有标签的根闭迹。各点分别对导数取远端极限，再把非负损失求和，得 (1)。

## 平均窗口

取 $64\le L\le R/8$，只在外端要求
$$
                g(R)\ \ge\ b X_R/R^3,\qquad b>0.                    \tag{2}
$$
有
$$
 \boxed{\begin{aligned}
  1\le C_b\bigg[&
       \frac{t_R}{\tau_L}
            + A_{\lfloor L/16\rfloor}\sum_{Q_{4L}} A\\
     &+\min\left\{\sum_{|w|>2L} h_R(w) A(w)^2,\
      \frac1{\tau_L}\sum_{|w|>2L} h_R(w)t(w)(K(w)+A(w)^2)\right\}
              \bigg].
 \end{aligned}}                                                   \tag{3}
$$
常数不依赖 $R/L$。先控制 (1) 的末值项。令 $o=0$，$S_L=\{L/8\le |j|\le L/4\}$。取[带背景的开迹](../../switch/background.md#定理)，背景为 $o-v$，令 $v$ 送远。只对固定有限个点使用一次与二次访问式，所得核为
$$
             D_{ij}=a_{o+i-j},\qquad D_{oj}=A(j).
$$
在从 $o$ 至 $x$ 的迹上以 $1/A(j)$ 加权各 $j\in S_L$ 的访问。总质量为 $A(x)$，一次矩为 $\sum_{S_L}D_{jx}$。二访及 Cauchy–Schwarz 给
$$
  \left(\sum_{j\in S_L}D_{jx}\right)^2
       \le 4A(x)\sum_{j\in S_L}\frac{D_{jx}}{A(j)}
                                  \sum_{l\in S_L} D_{lj}.
$$
由复 Wick 上界 $D_{lj}\le G(j-l)+G(j)$，内和至多 $C X_L$，且 $A(j)\ge A_L$ 由[位置比较](relative.md#以访问概率抽点)成立。故
$$
          \frac1{|S_L|}\sum_{j\in S_L}a_{o+j-x}
                         \le C A(x)/\tau_L.                           \tag{4}
$$
这些有限和也可全程留在有限图上，依次取自由极限和远端极限。

在 (1) 取 $i=o$，$j$ 均匀于 $S_L$，另独立取 $x$ 均匀于 $R\le |x|\le 2R$。此时 $A(x)\le A_R$，且 $G(x)\ge c_b g(R)$，因为 $g(R/2)\lesssim X_R/R^3$，由轴向对数凸性可将 (2) 的下界传到 $6R$。又有
$$
                     \mathbb E_x G(w-x)\le C_b g(R) h_R(w).
$$
对 $|w|\le 4R$ 用 $X_{6R}\lesssim X_R$，其余用[两尺度界 (1)](../../infrared/scale.md#结论与临界点)。所以只需控制 $\mathbb E_j\sum_w h_R(w)a_{3w-o-j}$。

若 $|w|,|w-j|$ 至少有一个不超过 $2L$，用 $a_{3w-o-j}\le 2A(w)A(w-j)$，且两距离之大者在 $[L/16,4L]$。其余点上 $h_R(w-j)\asymp h_R(w)$，同一乘积界和 $2uv\le u^2+v^2$ 给 (3) 中较粗的尾和。另一个尾和由[异根壳估计 (4)](three-shell.md#无正则性假设的壳估计)的逐点证明得到。该证明只在互换 $(w,j)\leftrightarrow(w-j,-j)$ 时移动 $w$，此时权重至多变动常数倍。代入 (4) 即得 (3)。

## 二进表述

置 $\alpha_j=2^{3j/2}A_{2^j}$，令 $L=2^l$，$R=2^n$。由 (3) 较粗的尾和及轴向位置比较，
$$
 \boxed{\quad
   1\le C_b\left[\frac{t_{2^n}}{\tau_{2^l}}+
   \sum_{j=0}^\infty
      2^{-\frac32(l-j)_+-(j-n)_+}\alpha_j^2\right].
 \quad}                                                            \tag{5}
$$
近项用 $A_{2^{l-4}}\sum_{j\le l+2}2^{3j/2}\alpha_j$，再用平方和上界。若 (5) 右侧的加权平方和小于 $1/(2C_b)$，就有 $t_{2^n}\ge (2C_b)^{-1}\tau_{2^l}$，跨度任意。若内端也有 (2)，可把 $\tau_{2^l}$ 换为 $b t_{2^l}$。这只给出了跨越一个区间的充分条件。$X$ 在该段增长很少，本身尚未证明就能保证加权平方和小。
