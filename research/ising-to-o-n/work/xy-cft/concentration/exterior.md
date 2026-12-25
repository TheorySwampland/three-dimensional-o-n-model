# 两枚固定小球对整个外部的联合预测

**条件推导，待复核。** 采用[偶磁词的外部平均](../mirror/average.md)的标度协变 XY 极限，$1<q=2\Delta\le3/2$，二点无接触。给定两点均有小磁窗，预测二者**分别中心化后的乘积**。只需一次固定宽度单球对外密度的对数矩，不用预设球壳 Markov 性或径向紧谱。用相似变换同时移动两个球，可以把位置平均恢复成固定球心、固定窗径、固定方向的估计。

## 结论

以 $\mathcal F(U)$ 表示开域 $U$ 中的全部真磁记录。假定有固定 $b>1$，使 $\mathcal F(B_1)$ 与 $\mathcal F(\overline B_b^c)$ 的联合律相对于其边缘乘积有密度 $k$，且
$$
                       \mathbb E_{\rm joint}(1+\log_+ k)^{D/2}<\infty .
                                                                         \tag{1}
$$
这里是真联合律下期望。固定立方体的假设增大 $b$ 后也足够，因为投影时可用凸函数 $x(1+\log_+x)^{D/2}$ 及条件 Jensen。$D$ 在下文给定。对 $b$ 放宽或单独缩小两组记录也保持该界。尚未由格点单独推出 (1)。

取两个以单位球内光滑实分量磁窗构成、在内部共同反号下为偶的磁多项式 $F,G$，次数上限 $d_F,d_G\ge2$ 为偶数。记
$$
 F_{s,x}=F(s^\Delta\Phi(x+s\,\cdot))-\mathbb E F(\Phi),
 \qquad G_{t,y}=G(t^\Delta\Phi(y+t\,\cdot))-\mathbb E G(\Phi).
$$
取任意固定 $x_0\ne y_0$，任意小常数 $a>0$，令 $\mathcal Y$ 为两个闭球 $\overline B_a(x_0),\overline B_a(y_0)$ 并集外的完整记录。置 $D=2(d_F+d_G)$。则
$$
 \boxed{\quad
 \left\|\mathbb E[F_{s,x_0}G_{t,y_0}\mid\mathcal Y]\right\|_2
                   \le C_{F,G,a,b,x_0,y_0}\, B_q(s)B_q(t)
 \quad}                                                               \tag{2}
$$
对充分小 $s,t>0$ 成立。这里 $B_q(s)=s^q$ 若 $q<3/2$，$B_{3/2}(s)=s^{3/2}\sqrt{1+|\log s|}$。两个窗径可以独立缩小。

## 三组密度与两次积分

在 $x_0,y_0$ 附近取固定小球 $C_1,C_2$，使各自的 $b$ 倍球不交，且仍在原来两个半径 $a/4$ 的球内。取 $X_1,X_2$ 为小球全部记录，$Y$ 为两个半径 $a/2$ 的闭球外全部记录。记各自边缘为 $\mu_1,\mu_2,\nu$。由 (1)，$X_1$ 和 $(X_2,Y)$ 的联合律有对数矩如 (1) 的相对密度 $k_1$；$X_2,Y$ 也有这样的密度 $k_2$。三组联合律相对于 $\mu_1\otimes\mu_2\otimes\nu$ 的密度就是 $k_1 k_2$。在真实联合律下直接相加对数，保留同阶的 (1)，无需对密度本身使用 Hölder。

固定两个内球 $C'_j\Subset C_j$。在 $\mu_1\otimes\mu_2$ 下把两球作为**独立**样本，根据[单球积分 (3)](../mirror/average.md#加权平移和)，对任意 $g\in L^2(C'_1\times C'_2)$、$n\ge2$，
$$
 \left\|\int g(x,y) F_{s,x}G_{t,y}\,dxdy\right\|_{L^n(\mu_1\otimes\mu_2)}
 \le C n^{(d_F+d_G)/2} B_q(s)B_q(t)\|g\|_2 .                       \tag{3}
$$
具体地，先固定第一份，对第二份用单球积分界，测试取 $y\mapsto\int g(x,y)F_{s,x}\,dx$。再以 Minkowski 将其 $L^2(dy)$ 范数移到 $L^n(\mu_1)$ 外，对每个 $y$ 在第一份中使用单球积分界。这样不须对一般核 $g$ 作有限秩假设。

对 $\nu$ 几乎每个 $Y$，把 (3) 中积分与 $k_1 k_2$ 配对，用[指数矩和对数矩的对偶](../mirror/average.md#在固定外记录上取对偶)得
$$
 \begin{aligned}
 &\left\|\mathbb E[F_{s,\cdot} G_{t,\cdot}\mid Y]\right\|_{L^2(C'_1\times C'_2)}\\
 &\hspace{8mm}\le C B_q(s)B_q(t)\,
   \mathbb E_{\rm joint}\!\left[(1+\log_+(k_1k_2))^{(d_F+d_G)/2}\mid Y\right].
 \end{aligned}                                                       \tag{4}
$$
左侧两个点独立积分，对可数稠密测试取上确界即可。右侧由 (1) 在 $L^2(\nu)$ 中有界。若将 (1) 中的 $D$ 增为 $p(d_F+d_G)$，$p\ge2$，则有 $L^p(\nu)$ 界。

## 两个球心恰由相似移动覆盖

固定一族接近恒等的仿射相似变换 $Tz=\rho O z+c$。对任意 $x\in C'_1,y\in C'_2$，取内球足够小便能选这样的变换使 $T x_0=x,T y_0=y$。取 $\rho=|x-y|/|x_0-y_0|$，转角取局部光滑截面，将旧有向线段的方向转到新方向即可。只须四个参数 $\theta$，包括尺度和三个旋转坐标。参数取固定紧立方体中的内部值。平移 $c$ 不进入窗口形状。

把 $F_{s,x}$ 的形状换成
$$
          F_{s,x}^{\theta}
             =F((\rho s)^\Delta\Phi(x+\rho s O\,\cdot))
                   -\mathbb E F(\Phi).
$$
$G$ 同样。固定 $s$，各参数导数由测试换元取得，仍为相同次数上限的中心化偶磁多项式，有限阶导数所用测试的上确界和支撑半径在参数域内一致有界。因此 (4) 及其至三阶的参数导数在 $L^p(\nu;L^2(dxdy))$ 中有一致的 $C B_q(s)B_q(t)$ 上界。参数 Sobolev 嵌入 $H^3\hookrightarrow C^0$ 和 Minkowski 给出
$$
 \left\|\left(\int \sup_\theta
     |\mathbb E[F^\theta_{s,x}G^\theta_{t,y}\mid Y]|^2\,dxdy\right)^{1/2}\right\|_p
                       \le C B_q(s)B_q(t).                            \tag{5}
$$
为从这里回到固定球心，要注意 $p>2$ 时不能直接交换两个积分的先后次序。

**二阶范数。** 当 $p=2$，在 (5) 中对每个 $x,y$ 使用上面选取的变换即可。因为 $T$ 把半径 $a$ 的两个球映到包含相应半径 $a/2$ 固定球的两个较大球，$T\mathcal Y$ 所读区域是 $Y$ 所读区域的子集。条件投影收缩和相似不变给
$$
      \|\mathbb E[F_{s,x_0}G_{t,y_0}\mid\mathcal Y]\|_2
           \le \|\mathbb E[F^{\theta(x,y)}_{s,x}
                           G^{\theta(x,y)}_{t,y}\mid Y]\|_2 .
$$
在 $C'_1\times C'_2$ 积分便给所需上界。

**较高阶。** 若 $p>2$，(5) 只控制位置积分之后的矩。将 (3) 的位置对偶改成 $p$，对 $g\in L^{p'}$ 用同一证明，将 (2) 中的 $B_q(s)$ 换为[单球定理](../mirror/average.md)的 $D_p(s)$，即 $s^q$ 若 $pq<3$，$s^q(1+|\log s|)^{1/p}$ 若 $pq=3$，$s^{3/p}$ 若 $pq>3$。该结论在 $p=2$ 以上不能直接代替恢复全部指数时所需的更强预测。
