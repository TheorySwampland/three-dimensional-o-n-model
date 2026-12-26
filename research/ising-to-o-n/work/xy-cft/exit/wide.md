# 大窗遇到小测试时在测量窗中挖孔

**研究推导，待复核。** 取[粗高斯检验](broad.md)的三维共形磁场 $P$。用单位格、光滑紧支的任意有界重叠粗窗，支撑总区域在 $B_{C m}$。令 $F$ 是真场上的读数，$\|F\|_2\le\omega$，$|F|\le1$，$0<\omega\le1$。例如
$$
          F=\mathbb E_Z f(S+Z),\qquad
       F=\big(\mathbb E_Z |f(S+Z)|^2\big)^{1/2}.
$$
插值余项可逐项用下述估计再用[插值系数界](broad.md#插值与结论)。若取任一固定复磁窗的指数，因每个固定矩有界，也可用 $\omega=1$ 版本。以下只在配对时用一次径向混合，不要求给出点腿接触积分。

## 真场外端与光滑测量

另给 $J$ 个二维测量窗 $h_i$，取大尺度 $W\ge2$，参数 $B\ge2+J$，要求
$$
        \|h_i\|_\infty\le B W^{\Delta-3},\qquad
        \|\Phi(h_i)\|_r\le C_r B \qquad(r<\infty).
$$
不要求各测量窗位置邻近。允许固定至多四个额外的线性磁窗 $v_l$ 满足同样界，或相应普通归一化速度的有限线性组合。置
$$
         X_i=\Phi(h_i),\qquad Y=X+\xi,\quad
         V=\prod_l\Phi(v_l),\qquad \xi\sim N(0,I).
$$
$\xi$ 与场独立。给光滑函数 $A(Y)$，在**实际报告律**下对某个 $p>2$ 有
$$
            \|A\|_p+\sum_i\|\nabla_i A\|_p\le H .
$$
若真空以外径向能量不低于 $\sigma>0$，$Cm\le W^{1/2}/4$，$B^2 W^{-(3-\Delta)/2}$ 充分小，则
$$
 \boxed{\quad
       |\operatorname{Cov}(A(Y)V,F)|
            \le C_p B^{C} H\omega\,
                  \left[(Cm/W^{1/2})^\sigma+
                              W^{-(3-\Delta)/2}\right] .
        \quad}                                                     \tag{1}
$$
$B$ 的幂可与 $p$ 无关。这里只需测试支在 $B_{Cm}$ 且普通二阶范数有上述界，不需要上确界或其径向投影为零。

将全部 $h_i,v_l$ 在 $B_{W^{1/2}}$ 内删去，记为 $\widehat h_i,\widehat v_l$，相应信号、速度添帽。由二点幂律及 Wick 界，每个删去的小窗在第 $r$ 阶范数中至多
$$
                C\sqrt r\, B W^{-(3-\Delta)/2}.
$$
故 $\delta=X-\widehat X$ 的欧氏长度在第 $r$ 阶范数中至多 $C\sqrt r\, B^2 W^{-(3-\Delta)/2}$。取任意 $2<p'<p$。对 $0\le t\le1$，
$$
     \|(\partial_i A)(X-t\delta+\xi)\|_{p'}
                              \le C_{p,p'}\|(\partial_i A)(Y)\|_p .
$$
事实上先给定真场，平移独立高斯，再对整个空间用 Hölder。密度比的固定矩只用 $\mathbb E e^{C_{p,p'}|\delta|^2}$，由上式在足够小的参数下有界。$A$ 本身同样成立。由一阶积分和 Hölder，
$$
        \|A(Y)V-A(\widehat X+\xi)\widehat V\|_2
                          \le C_p B^C H W^{-(3-\Delta)/2}.
$$
右边的常数只需有限个固定阶的速度及信号矩，$p$ 可以任意略高于二。删孔后的读数只在半径 $W^{1/2}$ 外及独立噪声上可测。积掉噪声，将中心化小测试从 $Cm$ 传播到 $W^{1/2}/2$ 得 (1)。

## 局部异常事件

再设 $W\ge\epsilon^{-1}$，$m\le\epsilon^{-1/20}$，$D=\epsilon^K$，$D\le\omega$。对事件 $E=\{Y\in E_0\}$，任取小的固定 $\theta>0$ 和任意大的 $N$，在[一致有限带准备](rare.md#一致径向准备)下有
$$
     \boxed{\quad
        \mathbb E[\mathbf1_E |F|]\le
                  C_\theta D^{-\theta}\omega\Pr(E)+C_{\theta,N}D^N .
         \quad}                                                     \tag{2}
$$
仍要求 $B^2W^{-(3-\Delta)/2}$ 足够小，常数也可依赖于 $K$。无须对 $E_0$ 的边界作正则性假设。

事实上令 $\widehat E=\{\widehat X+\xi\in E_0\}$。往返平移高斯以及 $|F|\le1$ 给任意小 $\delta>0$ 下
$$
  \mathbb E[\mathbf1_E |F|]\le C_\delta
               \big(\mathbb E[\mathbf1_{\widehat E}|F|]\big)^{1-\delta},
          \qquad
       \Pr(\widehat E)\le C_\delta\Pr(E)^{1-\delta}.
$$
现在 $\widehat E$ 只读孔外及独立噪声。反演后把该端置于单位球，至另一端的径向传播比至多 $C m/W^{1/2}\le C\epsilon^{9/20}$。用[低能估计 (1)](rare.md#一致径向准备)，取 $b$ 充分大使高带余项至多 $D^{2N+4}$，$h=D^{\theta/(4b)}$，$b'$ 充分大使 $h^{b'-b}\le D^{2N+4}$，便有
$$
  \mathbb E[\mathbf1_{\widehat E}|F|]\le
       C_\delta\omega\left(
             D^{-\theta/4}\Pr(\widehat E)^{1-\delta}
                            +D^{2N+4}\right).
$$
先对噪声取条件平均，$\|\mathbf1_{\widehat E}\|_{1+\delta/2}\le\Pr(\widehat E)^{1-\delta}$。若 $\Pr(E)<D^N$ 可直接用 $|F|\le1$。否则在上式中按 $\theta,N$ 选足够小的 $\delta$，得到 (2)。这也证明了对原本就支在孔外的事件的版本，所需准备阶数只取决于两端的幂次间距。

## 立体投影的近极区域

例如取主球半径 $L=\epsilon^{-1}$，反演为 $x\mapsto L^2 x/|x|^2$。反演前在 $c\epsilon\le|x|\le C M\epsilon$ 的环内取宽度 $\epsilon$ 的归一磁窗，幅度按该窗的 $\epsilon^{\Delta-3}$ 计算。令 $W=L^2/\epsilon=\epsilon^{-3}$。反演后的窗支于 $|y|\le C W$，其上确界至多
$$
                 C M^{6-2\Delta} W^{\Delta-3}.
$$
由反演权 $(L/|y|)^{6-2\Delta}$ 即得。每作一次归一微分 $W\partial_y$，至多再付固定的 $M$ 幂。按上确界及支撑，固定阶磁矩同样只付 $M$ 多项式。任意同步平移后仍有同样界。故 $M=\epsilon^{-\kappa}$、$\kappa$ 充分小时，(1) 在这些格的**全部**空间平移中给出一致的严格幂增益，(2) 给局部罕见事件的同一控制。若平移使整个簇远离测试，还可用小测试高能投影取得更高的距离幂以便积分。
