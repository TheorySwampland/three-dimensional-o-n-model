# 有限柱的不足至多付两向真空坐标的近二次幂

**研究推导，待复核。** 在[允许非磁正底的相对比较](relative.md)及同一实际窗口的假设下，不要求基点 $P$ 有任何完整物理谱隙条件。用[实际真空坐标](ray.md)作为额外的读数。令 $1<\rho<2$，$\eta>0$ 固定且 $\rho+\eta<2$，$a\ge4$，$q$ 为固定磁参照，$d\downarrow0$，$\mathscr L=\log(e/d)$。第零层格胞的对数原宽为 $t$。假设 $m_I(t)/\mathscr L\to\infty$，并有
$$
        d_j=\sup_{n\ge1}(1+n)^{-a}d_{\rho,B_n}(p_j,q)
                   \le C d
               \qquad(|j|\le C_0\mathscr L).
$$
窗口倍数在选好各幂后固定。

## 结论

有固定有限组正反真空坐标和常数 $C_1,c_1>0$，写
$$
   R_\pm=\sup_{|u|\le C_1\mathscr L}
          \big(\max_O |r_O^\pm(t+u)|+e^{-c_1 m_I(t+u)}\big),\qquad
            D=d+(R_+R_-)^{1/(\rho+\eta)} .
$$
要求所用时刻都在各坐标的共同邻域，且 $D\to0$。例如，若这些深处时刻的[偏移非中性表](offset.md)在所需的完整有限带上都趋零，则由[坐标的正幂上盖 (3)](ray.md#两个实际坐标)足够。

有固定 $\tau,\sigma,\eta'>0$，第零层上支在半宽 $D^{-\tau}$ 内的任一字母测试 $0\le F\le1$ 满足
$$
      \boxed{\qquad
          |p_0(F)-q(F)|\le D^\sigma q(F)+D^{\rho+\eta'} .
          \qquad}                                                   \tag{1}
$$
特别若 $d_0\ge c_0 d$，则一组固定的磁柱 $f_i$ 有
$$
      \boxed{\qquad
        d\le C\left(\max_i|(p_0-q)f_i|
                      +(R_+R_-)^{1/(\rho+\eta)}\right).
         \qquad}                                                     \tag{2}
$$
$\rho$ 可取充分接近一时，按 $R_++R_-$ 的幂可以预取任意接近二。这里不把 $R_\pm$ 作为实际速度或表的非中性部分的已知一次函数。$R_\pm$ 是两类不同有向的原始点表读数，每步均为有限词，[长度截断的误差](ray.md#一维主项的两向乘积)指数小。

## 只作一次整盒比较

取任意小的 $0<y<\min(1/20,\eta/12)$，$x=y/4$，$\tau=x/2$，$k=\lceil x\log_b(1/D)\rceil$，$H=b^k\asymp D^{-x}$，$R=\lfloor D^{-y}\rfloor$。用 $D$ 作距离上盖，在第 $-k$ 层取[未配准中心的整表检验](../precision/input.md#共同上盖)。将该页 $R$ 改为上述值，证明中所有体积项只减小，故仍有
$$
  |g_\Lambda|\le C\left(D^{1/3}+\mathbf1_O+
                              \sum_{i\in J}V_i+\mathbf1_N\right),
  \quad
  p(V_i)+q(V_i)\le D^{2/5},\quad
  \mu(O)\le D^{1/5},\quad \mu(N)\le D^{10}.
$$
此处 $\Lambda=B_{8R}$，$p=p_{-k}$，$\mu=(p+q)/2$，$J\subset B_{4R}$，$O$ 只在 $B_{2R}$ 外。每个 $V_i$ 只读以 $i$ 为中心的对数幂半宽。该项检验本身只用相对势、固定参照的磁谱及整盒通道，参见[共同上盖的取法](relative.md#空间和相对精度)。

由共同通道将 $F$ 提到这层，祖先支在 $B_{C H D^{-\tau}}$。如[投掉末层少数格胞](../precision/ratio.md#证明)，有 $F_i^+\ge F$，其祖先及私有数与 $i+B_{2H}$ 分离，$p(F_i^+)\le C p_0(F)$，$q(F_i^+)\le C q(F)$。所用倍率至少为 $D$ 的一个固定负幂。对 $F$ 与 $O$，倍率为 $R/(C H D^{-\tau})$ 以上。固定[任意环带幂的两端式 (1)](both.md#结论)的幂 $a'$，取到这些负幂的 $a'$ 次均给 $O(D^{10})$。预先将相应全部坐标的时间余量计入 $C_1\mathscr L$。于是实际侧
$$
  \begin{aligned}
   p(FV_i)&\le C\log^2(e/D)
                 \{p_0(F)D^{2/5}+D^{10}+R_+R_-\},\\
    p(F\mathbf1_O)&\le C\log^2(e/D)
                 \{p_0(F)D^{1/5}+D^{10}+R_+R_-\}.
  \end{aligned}
$$
参照侧用同样的两式，$R_+R_-$ 可去掉。确实按[分出真空后的磁估计](../precision/scale.md#相对于原概率的一次上盖)，固定高带和足够高的低带矩可在两个测试之间只付乘积及 $O(D^{10})$；其中一个外测可完整包围内测。

现在用 $p-q=(p+q)g_\Lambda$。各位置之和至多 $C D^{-3y}$ 项，$\rho+\eta-3y>\rho+3\eta/4$，且 $2/5-3y>1/5$，得
$$
     |p_0(F)-q(F)|\le C D^{1/6}(p_0(F)+q(F))
                                     +C D^{\rho+2\eta/3}.
$$
吸收即有 (1)，例如 $\eta'=\eta/2$，$\sigma=1/8$。不需在有误差的自由壁上再作一次主项比较。

## 取回原概率的矩

在 $(R_+R_-)^{1/(\rho+\eta)}\ge d$ 时 (2) 显然。否则 $D\le2d$。令 $B=B_n$，$n\le C_2\mathscr L$，$z=J_3(F_{p_0}^\sharp-F_0^*)$，$Z_B$ 为[固定参照的响应密度](../precision/tangent.md)。取 $0<\xi<\min(\sigma/2,\eta'/2)$，用正负对数尾各作一次 (1)，有
$$
          (p_{0,B}+q_B)\{|\log(p_{0,B}/q_B)|>d^\xi\}
                                 \le C d^{\rho+\eta'-\xi}.
$$
这已足够代替原来要求的任意高幂。具体在坏集上两份概率根的 $\rho$ 次误差至多该质量的固定倍。其质量也可在对偶一阶误差中直接加上。在好集上用原来的[整盒对偶与开根](../precision/tangent.md#在每个对数盒内取回原矩)，响应有任意预定高矩，超一次误差的指数取 $\gamma<\rho$ 满足 $\gamma+\xi(\rho-1)>\rho$。于是对某个 $c>0$，
$$
        \|p_{0,B}^{1/\rho}-q_B^{1/\rho}
                    -\rho^{-1}q_B^{1/\rho} Z_B\|_{\ell^\rho}
                           \le C_{C_2} d^{1+c}.
$$
最后用[有限柱检测](../precision/tangent.md#由有限柱检出同参距离)的峰盒半宽和固定柱左逆即得 (2)。

这里仍须在同一份磁参照周围分别控制正反方向。若两者都只知道是 $o(1)$，未能据此在 (2) 去掉最后一项。
