# 多个真外端下的整块平移解析界

**研究推导，待复核。** 三维零场最近邻自由 XY，$\beta_\chi$。沿用[整组滑动](slide.md#结论)的固定几何。$Q_0$ 是活动盒，$\mathcal E_R$ 为其余各盒及可选整半空间上的全部原格自旋，所有缝隙宽度至少为 $cR$。令
$$
                 T=1+\mathcal T_{\lfloor c'R\rfloor}
                   \le C R^{1-\delta},
$$
$c'$ 为[各个有界外端分片](round.md#多个分离端)的固定小常数。令 $U$ 是 $RQ_0$ 上实或复读数，可以随 $R$ 变化。用 $\tau_x$ 表格平移，$\Delta_i=\tau_{e_i}-1$，$\Delta^\alpha=\prod_i\Delta_i^{\alpha_i}$。

## 任意活动读数

固定 $1\le p<s$，$s\ge2$，也可 $s=\infty$。有
$$
    \boxed{\quad
     \|\mathbb E[\Delta^\alpha U\mid\mathcal E_R]\|_p
                \le \left(\frac{C(n+T)}R\right)^n\|U\|_s ,
                  \qquad n=|\alpha|\ge1 .
     \quad}                                                        \tag{1}
$$
常数依赖几何和 $p,s$，与读数、阶数及格距无关。若只测试各端的**有界乘积**，即只估计[滑动配对](slide.md#结论)的上确界，则 (1) 的 $T$ 可直接改为一。特别地，若标准柱曲率一致有界，则任意几个分离真外端的一枚联合有界测试，同另一枚任意有界活动读数的配对，在活动读数作整体移动时有真实的宏观解析半径。这里不要求活动读数有确定的磁场极限。

## 按自身平均尺度

还可保留活动读数本身的磁单位。设对固定 $d>0$，每个 $0<a\le1$ 与权 $w$ 都有
$$
   |w(x)|\le a^3(1+a|x|)^{-8}\quad\Longrightarrow\quad
           \left\|\sum_x w(x)\tau_x U\right\|_s\le M a^d .           \tag{2}
$$
此处 $w$ 可只取支在活动盒允许的小比例位移中的权。则
$$
     \boxed{\quad
        \|\mathbb E[\Delta^\alpha U\mid\mathcal E_R]\|_p
                   \le M\left(\frac{C(n+T)}{R}\right)^{n+d},
                                   \qquad n\ge0 .
        \quad}                                                      \tag{3}
$$
即使 $n=0$，$d$ 也不乘上滑动中损失的指数。对以下证明，统一权界中的 $8$ 可换成任意固定较大数，常数相应改变。为免大阶数问题，可在 (2) 补入 $\|U\|_s\le M$，这也可取点权推出。

## 一个方向的高频

设 $0<a\le a_*<1$、$l\ge1$ 为整数，$aR\ge c_0 l$。在一维格上取实偶核 $g$，支撑半径至多 $C_0 l/a$，$\|g\|_1\le C_0$，且
$$
                    |1-\widehat g(t)|\le C_0 e^{-c_1 l}
                                      \quad(|t|\le a).
$$
当读数 $V$、下面各平移及其合成读数都支在 $Q_0$ 的小比例加厚内时，任一坐标 $i$ 有
$$
        \left\|\mathbb E[(1-g(\tau_i))V\mid\mathcal E_R]\right\|_p
                    \le C e^{CT-c l}\|V\|_s .                       \tag{4}
$$
记 $g(\tau_i)=\sum_k g(k)\tau_{k e_i}$。

先令 $|V|\le1$。选择一个与 $e_i$ 相切的坐标半空间，距加厚盒固定正比例。把 $V$ 沿法向向内移动 $\lfloor c_2 R\rfloor$ 步后仍在活动侧。在反射空间中，原位置向量是移动后向量经 $A^{\lfloor c_2R\rfloor}$ 的像，且切向平移由酉算子实现。由[整反射空间的谱锥](../../ward/flux/cone.md#联合谱的下界)，
$$
         \|(1-g(\tau_i))A^{\lfloor c_2R\rfloor}\|
                       \le C(e^{-c_1 l}+e^{-c_3 R a}).
$$
在 $|t|\le a$ 用平坦性，在其外用能量下界 $c|t|$。给定这一面及其背侧后的普通二阶预测范数等于相应的反射范数。故[定量联合比较 (5)](round.md#插值保留幂次)给出 (4) 的 $p=1$ 版本。只做乘积配对时不付 $e^{CT}$。

对 $\|V\|_s=1$，先将 $V$ 在 $e^{c_4 l}$ 处截断，$c_4$ 足够小。在被截断量上再作高频差，仍有上面的小量。撤去截断只在一阶中付 $C e^{-c_4 l}$，因 $\|V\|_2\le1$。最后 $p>1$ 时用平凡的 $s$ 阶界插值，得 (4)，允许减小 $c$。关键是截断在高频差**以前**作。

## 有限支撑的近似低通

可取 $a_*<1/10$。对整数 $l\ge2$，取 $L=\lceil 20/a\rceil$，以积分一归一化圆周核
$$
            H(\theta)\propto
              \left|L^{-1}\sum_{r=0}^{L-1}e^{\mathrm ir\theta}
                                                   \right|^{2l}.
$$
取固定实偶光滑截断 $\chi$，在 $[-2,2]$ 为一，支在 $[-3,3]$，且 $0\le\chi\le1$。用概率 Haar 卷积
$$
                  \widehat g(\theta)= H*\chi(\,\cdot\,/a)(\theta).
$$
于是 $0\le\widehat g\le1$，逆 Fourier 表 $g$ 的支撑半径至多 $Ll$。对任意固定 $k\ge0$ 和整数 $0\le b\le l$，
$$
 \begin{aligned}
       \|\widehat g^{(k)}\|_\infty&\le C_k a^{-k},\\
       \int_{-\pi}^{\pi}|\theta|^b|\widehat g^{(k)}(\theta)|\,d\theta
                          &\le C_k C^b a^{b+1-k}.                   \tag{5}
 \end{aligned}
$$
确实归一化前在 $|\theta|\le c/(L\sqrt l)$ 上核有常数下界。在 $|\theta|\ge a$ 上，未归一的核至多 $(\pi/(L|\theta|))^{2l}$。积分后 $H$ 在该处的质量至多 $C e^{-c l}$，$b$ 阶绝对矩至多 $C^b C a^b$，因此在 $[-a,a]$ 有所需平坦性。卷积的导数只落在 $\chi$ 上，给 (5)。取 $k=0,2$ 分别直接估计及积分两次分部，得 $\|g\|_1\le C$。

## 逐级求和

选常数 $A$ 大、$\epsilon$ 小，置
$$
  B=\lceil A(n+T)\rceil,\quad
  a_0=B/(\epsilon R),\quad
  a_j=2^j a_0,\quad l_j=\lceil B 2^{j/2}\rceil .
$$
$a_0>a_*$ 时调大结论中的常数，用 $\|\Delta^\alpha\|_{\ell^1}\le 2^n$ 即可。否则取到最大的 $J$ 使 $a_J\le a_*$。每档以上一节方法作 $g_j$，三轴乘积记为 $P_j$。所有档的支撑半径之和至多
$$
                   C\sum_{j=0}^J l_j/a_j \le C'\epsilon R .
$$
连同差分平移仍在预留的加厚盒内。总算子用恒等式
$$
             1=\prod_{j=0}^J P_j+
                \sum_{j=0}^J (1-P_j)\prod_{k>j}P_k .               \tag{6}
$$
记 $S_j=\prod_{k>j}P_k$。有实空间权界
$$
       |(\Delta^\alpha S_j)(x)|
         \le C^{n+1} a_j^{n+3}(1+a_j |x|)^{-8}.                      \tag{7}
$$
对首项 $\prod_{j=0}^J P_j$ 也有 $a_0$ 版本。给出阶数一致性的细节。沿一轴取 $\alpha_i=h$。一维乘积 $P(\theta)=\prod_{k>j}\widehat g_k(\theta)$ 满足 (5)，尺度换成 $a_j$，$0\le b\le n$，只需导数阶至八。把第一枚 $\widehat g_{j+1}$ 连同落在它的导数用加权一阶界，其余取上确界，零阶因子不超过一。Leibniz 求和的导数费用按 $\sum_{k>j}a_k^{-1}\le a_j^{-1}$ 控制。若乘积空，则 $a_j\ge a_*/2$，同一估计直接成立。再把 $P$ 乘 $(e^{\mathrm i\theta}-1)^h$，新函数的 $m$ 阶导数一阶范数至多 $C^{h+1}a_j^{h+1-m}$，$0\le m\le8$。因为其中有 $t$ 次微分落在新因子上时，模至多 $C^h(1+h)^8|\theta|^{(h-t)_+}$，仍在 (5) 的范围。取零阶和八阶，逆变换后得到 (7) 的一维版本。三轴相乘即得 (7)。

在 (6) 中把差分放在每项的细层乘积上。只用 (7) 的一阶求和得到 (1) 所需输入，或按 (2) 得
$$
              \|(\Delta^\alpha S_j)U\|_s
                      \le C^{n+1} M a_j^{n+d}.
$$
对 $1-P_j$ 用三轴逐一望远镜，每个加项保留一个方向的 $1-g_j$，其它因子的 $\ell^1$ 范数为常数。由 (4)，条件预测总和上界为
$$
     C^{n+1} M a_0^{n+d}
          \left[1+\sum_{j\ge0}
                 2^{j(n+d)} e^{CT-c B2^{j/2}}\right].
$$
先取 $A$ 足够大，括号有界，得到 (3)。取 $d=0$、$M=C\|U\|_s$ 即得 (1)。全部几何常数只依赖固定的相对缝宽及有限分割，$\epsilon$ 可在用 (4) 前按几何固定，因 $a_j R/l_j$ 有固定正下界。

若 $T$ 有界，将活动盒在一固定小邻域内移动。对任一外端联合有界测试，配对沿收敛子列的连续极限有各阶导数上界 $(C n)^n\|U\|_s$，故实解析。事实上一次差分给等度连续，各次缩放差分的极限由弱导数唯一决定，下一次差分给一致紧性。若只要求有界活动读数，则不需要先验的共同位置导数。
