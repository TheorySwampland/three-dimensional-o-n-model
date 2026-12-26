# 三分量易轴的对数半径位移与冻结弱场

研究推导，待复核。三维最近邻，$N=3$，$\beta\in\mathcal D_3$ 且 $m_*(\beta)=0$。记 $\pi$ 为原零场平移不变态，$X,Y,Z$ 为三根正交坐标。按 $\pi$ 抽取 $r_i=|X_i|$，在同一张表上取边强 $t r_i r_j$、场 $h r_i$ 的符号 Ising。记其[每点增压](box.md#冻结压强的统一逼近)为 $P^{(1)}_\beta(t,h)$，$\bar m_i^r(t,h)$ 为全格自由极限的单位符号均值。

## 结论

对每个固定 $t>\beta$，存在 $C_t<\infty$，使 $h>0$ 充分小时
$$
 \boxed{\qquad
   \pi[r_0\bar m_0^r(t,h)]\ge
          \frac{P^{(1)}_\beta(t,h)}{h}
               \ge \exp\!\left[-C_t\sqrt{\log(1/h)}\right].
            \qquad}                                                   \tag{1}
$$
特别是冻结磁化的场强对数指数为零。右端仍趋于零，因而没有证明 $t>\beta$ 时的冻结正磁化，也没有改变原球面模型的温度。与[冻结盒的下界](box.md)相比，这里用到了严格的符号温差及已有的[三分量弱易轴线性下界 (1)](../disorder/axis.md#从不可和到任意弱的易轴有序)。

证明的关键是对数位移的尾。先在有限偶周期上写 $r^+$ 为真球面图另加
$$
                \sum_i (u X_i^2+H X_i),\qquad 0\le H\le u\le1
$$
后的 $X$ 绝对值表，$r^0$ 为原零场表。对每个固定 $0<d\le1$，可耦合两表使
$$
 \boxed{\qquad
 \limsup_{L\to\infty} \Pr\{ r_i^+> e^d r_i^0\}
       \le C\exp\!\left[-\frac{c\,\log^2(1/u)}{1+\log(1/d)}\right]
              \qquad (0<u\le u_0(d)).
             \qquad}                                                  \tag{2}
$$
耦合可取平移不变，常数不依赖 $i,H$。式 (2) 只需 $m_*(\beta)=0$，不需发散点假设。只使用偶周期的热力极限，此处没有任意全自旋边界的比较。

## 从一根符号转向一个圆周

将所加的势改成
$$
    u(c_\theta X_i+s_\theta Y_i)^2+H(c_\theta X_i+s_\theta Y_i),
      \qquad c_\theta=\cos\theta,\quad s_\theta=\sin\theta,
                \quad 0\le\theta\le \pi/2 .
$$
记此律为 $\mu_\theta$，平方记录 $a_i=X_i^2$ 的律为 $\lambda_\theta$，令 $v_i=\sqrt{1-a_i}$。给定 $a$，定义
$$
   p_i^\theta(a)=\mu_\theta(X_iY_i\mid a).
$$
由真实球面共同转动，任意光滑 $F$ 满足
$$
       \partial_\theta\lambda_\theta F
             =-2\sum_i\lambda_\theta(p_i^\theta\partial_i F).
$$
在此有限图上，$p_i^\theta$ 是闭立方体上的光滑函数。给定 $a$ 后对独立的符号与圆周先验积分，展开后在每点只保留 $\sqrt{a_j}$ 及 $\sqrt{1-a_j}$ 的偶次幂，分母处处正。该函数在 $a_i=0,1$ 两端都为零。此外 $p_i^\theta\ge0$，因为再给定全部绝对坐标时，各色符号间的混合键及场都非负。

从 $\lambda_0$ 出发，解常微分方程 $\dot a_i=-2p_i^\theta(a)$。解沿全程留在闭立方体，内部点留在内部，推前律正是 $\lambda_\theta$。最后一点可在上式用由反向流生成的时间相关测试函数验证。注意此处 $\lambda_0$ 带有 $X$ 向势，对应 $r^+$。在这个流上
$$
       \log\frac{r_i^+}{\sqrt{a_i(\pi/2)}}
           =\int_0^{\pi/2}\frac{p_i^\theta(a(\theta))}
                                      {a_i(\theta)}\,d\theta .       \tag{3}
$$

在 $YZ$ 圆周上另取一张确定振幅表 $v$，内边强 $\beta v_i v_j$，写 $Y_i=v_i\cos\varphi_i$，单点势取 $uY_i^2+3uY_i$。以 $b_i(v)$ 表示此图的单位角余弦均值。则逐点有
$$
                   0\le p_i^\theta(a)\le C a_i b_i(v) .              \tag{4}
$$
这里 $a_i$ 的一次幂使 (3) 在原点附近也适用。

证明时再给定除 $i$ 外所有 $X$ 符号。记
$$
       A=\beta\sum_{j\sim i} X_j+H c_\theta,\qquad
       B=2u c_\theta s_\theta,\qquad r=\sqrt{a_i}.
$$
$|A|\le6\beta+1$，$0\le B\le u$。先不放含 $X_i$ 符号的因子，以 $\langle\cdot\rangle$ 表示所得圆周律。其单点二次系数是 $u s_\theta^2$，实一次场为 $H s_\theta+B X_j$，在 $i$ 处只有 $H s_\theta$。故
$$
             |\langle Y_i\rangle|\le v_i b_i(v).
$$
确实负场只是余弦相位，按[任意相位与全同向的比较 (3)](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)先取绝对值，再用圆周 Ginibre 增加各系数。二次项给二倍角余弦，系数非负。又只留同点一次场给 $b_i(v)\ge c u v_i$。

补回 $i$ 的符号，该条件下的混合均值是
$$
       \frac{r\langle Y_i\sinh(r(A+B Y_i))\rangle}
                       {\langle\cosh(r(A+B Y_i))\rangle}.
$$
分母至少一，分子把双曲正弦换成 $\sinh(rA)$ 后误差至多 $C r^2 u v_i^2$，主项至多 $C r^2 v_i b_i(v)$。由上述下界即可得 (4)。

## 速度的任意高矩

$b_i$ 随 $v$ 增加。$\mu_\theta$ 下 $YZ$ 平面半径表被 $\mu_{\pi/2}$ 下同一张表随机支配，见[同一根的开路染色 (1)](../anisotropy/root.md#逐条路的表示)。在本例也可直接用上面的单调流。再把 $\mu_{\pi/2}$ 中沿 $Y$ 的 $H$ 增至 $3u$，所得 $\mu_*$ 的 $v$ 律继续增加。因为此时是符号与圆周的分割，裕量为正的圆周一次、二次角作用仍满足[半径格条件](spray.md#半径的最大外界和最小外界)，增加同向一次场的配分比递增。相同理由，$\mu_{\pi/2}$ 的 $|X|$ 律被原零场的 $r^0$ 律支配。可在 (3) 的末端粘合这个耦合，令 $r_i^0\ge\sqrt{a_i(\pi/2)}$，并对周期平移作平均。

写 $M=\mu_*Y_i$，$A_2=\mu_*(Y_i^2-Z_i^2)$。存在 $\alpha>0$ 使
$$
              \limsup_{L\to\infty}(M+A_2)\le C u^\alpha .            \tag{5}
$$
给出仅用熵估计的理由。在周期内切出边长 $\lfloor L/2\rfloor$ 的立方体，$\mu_*$ 的边缘相对真实零场 $\pi$ 的熵至多 $C(u L^3+L^2)$，逐个去掉势及穿界边即可。由[任意点集的全自旋输运 (2)](../sampling/sparse.md#结论)，可在该盒上使两律的平均不等率为 $O((u+1/L)^\alpha)$，取该处任一可用正指数。由平移不变性及零场的内旋转不变性得 (5)。若原模型已有磁化，这个步骤没有使用依据。

对任一二次幂 $k\ge1$，按[易轴中条件圆周的高矩 (1)](../anisotropy/clock.md#结论)用于 $\mu_*$ 的 $YZ$ 平面，结合 (4) 得
$$
    \lambda_\theta\left[\left(\frac{p_i^\theta}{a_i}\right)^{k^2}\right]
      \le C^{k^2}\mu_* b_i(v)^{k^2}
      \le C^{k^2} k^{1/2}(M+C\sqrt{k A_2})^k .
$$
此处所有体积、相位和 $H$ 共用一组常数。由 (3) 的积分 Jensen、Markov 及 (5)，得
$$
 \limsup_{L\to\infty}\Pr(r_i^+>e^d r_i^0)
   \le (C/d)^{k^2} k^{1/2} (C\sqrt k\,u^{\alpha/2})^k .
$$
对固定 $u,d$ 先取热力极限，再取不超过
$c_1\log(1/u)/(1+\log(1/d))$ 的最大二次幂，$c_1$ 足够小。对充分小 $u$ 得 (2)。

## 用同一张强图吸收半径损失

记 $P_L^r(t,h)$ 为给定记录的周期 Ising 每点对数增压，$M_L^r(t,h)$ 为其场导数。取 $0<d\le1$ 使 $\beta e^{2d}\le t$。在 (2) 的耦合上，将 $r_i^+>e^d r_i^0$ 的位置集合记为 $D$。只在 $D$ 上将 $r^+$ 置零，每点增压的绝对变化至多 $C |D|/L^3$，因为只动邻边和单点场。其余位置用 Griffiths 增加内边及场，得到
$$
      P_L^{r^0}(t,e^d H)
          \ge P_L^{r^+}(\beta,H)-C|D|/L^3
          \ge \tfrac12 H M_L^{r^+}(\beta,H)-C|D|/L^3.                \tag{6}
$$
末步是 Ising 磁化关于非负场的凹性。也可用零点乘积中 $\log(1+x)\ge x/(1+x)$。这里 $M_L^{r^+}$ 自身包含测量时的振幅。

均值 $\mathbb E M_L^{r^+}(\beta,H)$ 恰是 $u X^2+H X$ 的真实周期磁化，因为给定绝对值后平方项不影响符号。对每个 $H>0$，其体积下极限至少为[三分量弱易轴磁化](../disorder/axis.md#从不可和到任意弱的易轴有序) $m_X(\beta,\beta,u)\ge c u$，由压强在 $0,H$ 的割线和零点处右导数即可。左侧期望先平铺固定大小的自由盒，每点只付盒长倒数阶误差，故体积极限是 $P^{(1)}_\beta(t,e^dH)$，见[盒压强 (3)](box.md#冻结压强的统一逼近)。取 $H=e^{-d}h$ 得
$$
      P^{(1)}_\beta(t,h)
             \ge c h u-C\exp\big(-c_t\log^2(1/u)\big),
                    \qquad 0<h\le u,\quad u\le u_0(d).
$$
令 $u=\exp(-K_t\sqrt{\log(1/h)})$，取固定 $K_t$ 足够大就得到 (1) 后半。自由盒内凸性给 $h M_L\ge P_L$，自由场磁化随增图增加，在 $\pi$ 下取平移平均后用全格自由核作上界，得到 (1) 前半。
