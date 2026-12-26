# 五坐标改值只检验一次确定的单坐标平移

**有限维定理及条件推论，研究推导待复核。** 接[改值后的极点估计](five.md)。不用先固定五个实际值再解输运逆方程，只在标准高斯空间的一枚坐标上做确定平移。与[四维球平均](../witten/average.md)不同，这里对真实改值所选的同一个中心取趋零的球列，连续两球的平均比较不要求知道中心的密度。下文未证所需的报告增量界。

## 确定平移

取[坐标改值](minor.md#有限表)的 $n\ge j$、$|X_i|\le a\le1$、$Y=X+Z$ 和凸输运 $G=F^{-1}$。固定任意 $j$ 元集 $I$。允许看过 $Y$ 后任选 $Y^\circ$，只要求
$$
        F_{I^c}(Y^\circ)=F_{I^c}(Y),
                    \qquad |Y^\circ_I-Y_I|_\infty\le 3a .
$$
令 $T$ 为从 $\mathbb R^n$ 到实 Hilbert 空间的线性映射，$W$ 为标准高斯。取固定 $q>\gamma>j$，$B\ge1$。假设对任意 $i\in I,\ |t|\le1$，
$$
      E\min\big(1,\|T G(W+t e_i)-T G(W)\|\big)^q
                                  \le B |t|^\gamma .               \tag{1}
$$
对 $\gamma=q>j$ 同样成立。则任给 $0<\eta<1-j/\gamma$，任意 Borel 集 $E$ 和 $0<\delta\le1$ 有
$$
   \boxed{\quad
       \Pr(TY^\circ\in E)\le
               C_{j,q,\gamma,\eta} B\delta^{-q}
                  \Pr(TY\in E_\delta)^{1-j/\gamma-\eta},
       \quad}                                                      \tag{2}
$$
其中 $E_\delta$ 是开 $\delta$ 邻域。特别地常数与总维数、$a$ 及 $T$ 无关。

证明时在同一份真实样本上记 $W=F(Y)$，$W^\circ=F(Y^\circ)$，$g=TG$。两者只在 $I$ 上有别，差的最大范数至多 $5a$，由逐坐标位移。独立另抽均匀于 $[-1,1]^I$ 的 $U_l$，置 $r_l=2^{-l}r$，$0<r\le1/4$，$V_l=W^\circ+r_l U_l$。在给定共同的 $W_{I^c}$ 后，$(V_l)_I$ 在 $v$ 的密度至多
$$
           C_j r_l^{-j} e^{C_j |v|}\varphi_j(v),
$$
其中 $\varphi_j$ 是标准高斯密度。事实上只须 $W_I$ 落在距 $v$ 至多六的最大模盒，积分标准高斯即可。即使再给出 $V_l$，条件于中心和 $V_l$ 时 $(V_{l+1})_I$ 仍是均匀小盒，在 $v+u$ 的密度至多 $C_j r_l^{-j}\mathbf1_{\{|u|_\infty\le2r_l\}}$。这就给两份值的联合上盖。

因此对任意确定 $u$ 满足 $|u|_\infty\le2r_l$，只需用高斯律乘 $e^{C_j|W_I|}$ 估计 $g(W+u)-g(W)$，再在 $u$ 盒上均匀平均，外付 $C_j r_l^{-j}$。将这项差沿 $j$ 个坐标望远镜，前序位移只将指数权换成另一份 $e^{C_j(1+|W_I|)}$。对任意 $0<t\le1$，用 (1)、Markov 和一次 Hölder，故
$$
    \Pr(\|g(V_{l+1})-g(V_l)\|>t)
                \le C B r_l^{-j+\gamma(1-\eta)}t^{-q}.
$$
取 $t_l=c\delta\,2^{-\beta l}$，$\beta>0$ 足够小使 $\beta q<\gamma(1-\eta)-j$，$c$ 取至 $\sum t_l\le\delta/2$。由于 $V_l\to W^\circ$ 及 $g$ 连续，求和得到
$$
       \Pr(\|g(W^\circ)-g(V_0)\|>\delta/2)
                      \le C B\delta^{-q} r^{\gamma(1-\eta)-j}.
$$
$g(V_0)$ 落在 $E_\delta$ 的概率至多 $C r^{-j}\Pr(g(W)\in E_\delta)^{1-\eta}$。取 $r=\Pr(g(W)\in E_\delta)^{1/\gamma}/4$，零概率时送 $r\downarrow0$，得 (2)。

## 极点上的具体检验

令 $N,U,T$ 如[稀疏设计](five.md#真实实验)，$Y=U+Z$。将 $G$ 取为该表的高斯到报告的凸输运。下列条件可替换[五坐标检验 (1)](five.md#真实实验)而保留相同的可数性结论。

对每份场，某个固定 $B_0$，所有充分大的二幂 $h$，在几何概率至少 $N^{-B_0}$ 的设计上可取一个允许的 $a$ 使
$$
   \boxed{\qquad
       E\min\big(1,\|T G(W+t e_i)-T G(W)\|\big)^{13}
                         \le N^{B_0}|t|^{13}
                  \quad (|t|\le1,\ 1\le i\le n).
         \qquad}                                                   \tag{3}
$$
若只对 $|t|\le N^{-C_0}$ 成立，增大 $B_0$ 即可。也可以取任意固定 $q\ge\gamma>12$ 代替两处十三。只需 (1) 的上界，对各坐标还允许先取均值，因 $n$ 只按 $N$ 的固定幂增长。

说明 (2) 如何保持实际四形式所需的幂次。本节按 $j=5,\ p=7/6$ 取 $\eta$ 充分小，使 $\zeta=1-5/\gamma-\eta>p/2$。取[五形式的改值](five.md#一份五形式的改值)中的截断 $\alpha_0$。定义
$$
 f(x)=\left| E_{Z'}(\Lambda^5T^*)\,
                 (d\alpha_0)(x+(1-TT^*)^{1/2} Z')\right|.
$$
故 $f(TY^\circ)=|d\widetilde\alpha(Y^\circ)|$。由同文 (3) 及密度二阶比较，
$$
   \sup f\le C D^{-4},\qquad
          \sup_{\|x-X\|\le1}f(x)^2
                      \le C E_{Z'} |d\alpha_0(X+Z')|^2 .            \tag{4}
$$
$X$ 为真磁信号。仍以任意高的固定幂筛选设计，使 $\Pr(\|TY-X\|>1/2)\le C_J N^{-J}$，先保证 (3)。用 (2) 于 $E=\{x:f(x)>s\}$、$\delta=1/4$，得
$$
 \Pr(f(TY^\circ)>s)
       \le C N^{B_0}\left[
           \min\left(1,\frac{C\|d\alpha_0\|_2^2}{s^2}\right)^\zeta
                           +C_J N^{-J\zeta}\right].
$$
因为 $2\zeta>p$，从零至 $C D^{-4}$ 积分尾概率，给
$$
           \|d\widetilde\alpha\|_{p,\mathcal L(Y^\circ)}
                 \le C N^{B_0/p}
                    \big(\|d\alpha_0\|_2+C_J D^{-4}N^{-J\zeta/p}\big).
$$
正好替换[改值估计 (4)](five.md#一份五形式的改值)，其余证明不变。只做有限维改值时，$n<5$ 仍可略去该步。这个推导不要求得到 $Y^\circ-Y$ 本身的任意负幂尾。

## 原格版本

可先对各有限 $h$ 固定几何和 $N$，在实现该磁场的格距列上用原格信号求 (3)。只须沿子列有同一 $B_0$，振幅可以变动。确实振幅可另取收敛子列，原格信号按律及全部矩收敛。报告密度和各阶导数在紧集上一致收敛。把各个 $G$ 写为凸梯度，其位移由 $a_*$ 一致控制。固定维数下将凸势在零定为零，在紧集等度连续。取局部一致极限，则梯度在极限凸势可微的每一点收敛，由差商的双侧夹逼得到。极限梯度推标准高斯到极限报告，故由凸输运的唯一性就是极限表的 $G$。单个确定平移后的高斯仍绝对连续，两处可以一并取极限。因而每个 $i,t$ 的 (3) 传到极限，常数相同。这里没有对趋零的 $t$ 和格距交换上确界。
