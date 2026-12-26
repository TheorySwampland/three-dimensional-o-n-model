# 一枚真实磁制备与两个截面的模共轭

**条件定理，研究推导待复核。** 在三维零场自由 XY 的 $\beta_\chi$ 取 [W](../normalization.md)。右楔 $W_0=\{u>0,v<0\}$，$\mathcal M=M(W_0)$，$J,\Delta_W$ 为其模共轭和模算子。记
$$
  H_0=P_u,\quad p=P_v,\quad k=P_y,\quad Q_0=P_{y^2},\qquad
       d=\Delta-1/2\in(0,1/4),\quad \alpha=1-2d .
$$
$Q_0$ 用外楔交。置
$$
          A_b=e^{-ibH_0}e^{-iQ_0/b},\qquad
          J_b=A_b J A_b^*,\qquad U_b(T)=A_{be^T}^* A_b
                                  \quad(b\ne0,\ T>0).
$$
对 $b>0$，$J_b$ 是[外截锥](../atlas/detector.md#结论) $\mathcal N_b=A_b\mathcal M A_b^*$ 的模共轭。$U_b(T)$ 共轭把右楔送入自身，等价于 $\mathcal N_b\subset\mathcal N_{be^T}$，见[抛物线剖面的传递](../modular/drift.md#逐步传递剖面)。$J U_b(T)J=U_{-b}(T)$。

## 物理测试

固定第一实磁场，取任一非负非零的 $f\in C_c^\infty(W_0)$，$\xi=\phi(f)\Omega$。下列任一标量有限即给全阶磁共形。

* 直接在 $\xi$ 上比较两份酉
$$
   \boxed{\qquad
       \sum_{n=1}^\infty e^{-\alpha n}
               \int_0^\infty
      \|(U_b(n)-U_{-b}(n))\xi\|^2\,\frac{db}{b^2}<\infty .
           \qquad}                                                  \tag{1}
$$
  这里被积的范数也等于 $\|(J_{be^n}-J_b)A_b J\xi\|$，由 $U_{-b}=J U_bJ$ 和 $J_b A_b=A_b J$。特别 $b\ge1$ 的部分自动有限。
* 或只在 $\xi$ 上比较两份模实配对
$$
    \boxed{\qquad
       \sum_{n=1}^\infty e^{-\alpha n}
          \lim_{b\downarrow0}
             \frac{\langle A_b\xi,(J_b-J_{be^n})A_b\xi\rangle}{2b}
                   <\infty .
            \qquad}                                                 \tag{2}
$$
  每个商非负，随 $b\downarrow0$ 单调不减，故也可把极限移到求和外。单一求和的下极限有限已经足够。测试 (2) 还可将 $\xi$ 换成[一枚等时磁点](#点磁制备的精确系数)，此时配对按共同涂抹极限读。

没有从 W 得出这两份积分的有限性。它们均不需要随时刻改变 $f$ 或对能量图核心作检验。

## 横向自由因子

用[两对 Weyl 坐标](../atlas/causal.md#三种半径)分解，在 $p>0$ 上
$$
       H_0=p^{-1}(k^2/4+H),\qquad Q_0=p(Y^2+Q),
              \qquad H=\mathsf M^2/4,\quad Q=R^2,\quad R=\widehat R .
$$
用 $F_b(T),D_T$ 指[质量端的热步和能量](outward.md#端点与实时间积分)，上标 $0$ 表示将 $H,Q$ 改用 $H_0,Q_0$。令 $\tau=1-e^{-T}$。在 $p$ 纤维，
$$
        F_b^0(T)=\big(S_T^Y e^{-b\tau k^2/(4p)}\big)
                                       \otimes F_{b/p}(T),
      \qquad (S_T^Y h)(Y)=e^{-T/2}h(e^{-T}Y).
                                                                    \tag{3}
$$
对实 $b>0$ 直接以一维热核配方，写 $a=b/p$，其指数为
$$
       \frac{Y^2}{a e^T}-\frac{(Y-Y')^2}{a(e^T-1)}
                         -\frac{Y'^2}{a}
                      =-\frac{(Y'-e^{-T}Y)^2}{a\tau}.
$$
雅可比给 $e^{-T/2}$。按张量积和 $p$ 的直积分即得 (3)，增长权用截断和闭性。故同样有收缩、右半平面全纯及虚轴非零处的酉边值，$F^0_{-ib}(T)=U_b(T)$。真空上的 $F_b^0$ 是恒等。

[Poisson 公式](outward.md#解析边界)适用于 $F^0$。因而对任意物理向量 $\zeta$，允许读数无穷，有
$$
 \begin{aligned}
   D_T^0[\zeta]
      &:=\lim_{b\downarrow0}
             \frac{\|\zeta\|^2-\|F_b^0(T)\zeta\|^2}{2b}
       =\frac1{2\pi}\int_0^\infty
                 \|(U_x(T)-U_{-x}(T))\zeta\|^2\frac{dx}{x^2}\\
      &=\int_{p>0}
          \left(\frac{\tau k^2}{4p}\|\zeta_{p,k}\|^2+
                      \frac1p D_T[\zeta_{p,k}]\right)
                                                 \frac{dp}{p}\,dk .
 \end{aligned}                                                       \tag{4}
$$
末行把 (3) 范数平方中的自由热损失先扣除，再取质量损失，二者的商均随 $b\downarrow0$ 不减，故可单调换序。

## 两个模共轭

$\xi$ 属于右楔的标准实子空间。可由实涂抹场的有界自伴截断逼近，也可直接在一次谱上用[楔带解析](../action/pair.md)。$U_b(T)$ 保持此实子空间，故
$$
 \begin{aligned}
     \langle A_b\xi,J_{be^T}A_b\xi\rangle
       &=\langle U_b(T)\xi,J U_b(T)\xi\rangle\\
       &=\|\Delta_W^{1/4} U_b(T)\xi\|^2
        =\|F_b^0(T)\Delta_W^{1/4}\xi\|^2 .
 \end{aligned}                                                       \tag{5}
$$
最后一步用[楔带中点](mirror.md#楔带中点)的反向版本。具体地，$V_z$ 为右楔推进，$V_{i\pi/2}=\Delta_W^{1/4}$，实边共轭为
$$
    V_z U_b(T)V_{-z}=
       e^{i e^{-z}Q_0/(be^T)}
       e^{i b(e^T-1)e^z H_0}e^{-i e^{-z}Q_0/b}.
$$
这是 $F^0_{-ib e^z}(T)$ 的实边，开带 $0<\Im z<\pi$ 内由 (3) 为收缩。在中点读得 $F_b^0(T)$。对标准实向量直接以 $V_z\xi$ 乘此算子，开带全纯、实边连续，故与 $V_z U_b(T)\xi$ 相同，得 (5)。$T=0$ 时 (5) 右端为 $\|\Delta_W^{1/4}\xi\|^2$。故 (2) 正是
$\sum_{n\ge1}e^{-\alpha n}D_n^0[\Delta_W^{1/4}\xi]<\infty$，其单调性亦由 (4) 之前的 Poisson 公式得到。

## 在一份质量纤维上取非零迹

由 (4)，若 (1) 或 (2) 成立，则对相应的 $\zeta=\xi$ 或 $\Delta_W^{1/4}\xi$，几乎每个 $(p,k)$ 满足
$$
             \sum_{n\ge1}e^{-\alpha n}D_n[\zeta_{p,k}]<\infty .
$$
在第一实磁场的一次谱上，$\zeta_{p,k}=I h_{p,k}$。略去共同非零常数，两种 $h$ 分别为
$$
 \begin{aligned}
   h_{p,k}(m)&=\int f(u,v,y)
               e^{iu(k^2+m^2)/(4p)+ivp+iky}\,du\,dv\,dy,\\
   h_{p,k}^{\rm mid}(m)&=\int f(u,v,y)
               e^{-u(k^2+m^2)/(4p)+vp+iky}\,du\,dv\,dy .
 \end{aligned}                                                       \tag{6}
$$
第二式用同一推进的带中点。两者对固定 $p>0,k$ 都是 $m$ 的偶 Schwartz 函数，属于 $H$ 形式域。由[一次半径的微分式及谱序](../atlas/causal.md#标量的一次坐标)，它们也在 $R$ 域，一次动能的边界导数项因 $h'(m)=O(m)$ 消失。

对中点式取 $k=0$，磁迹 $\int m^{2d-1} h_{p,0}^{\rm mid}(m)dm$ 严格正。对第一式取 $k=0$，磁迹为
$$
        \tfrac12 (4p)^d\Gamma(d)e^{i\pi d/2}
                        \int u^{-d} f(u,v,y)e^{ivp}\,du\,dv\,dy .
$$
先加 $e^{-\epsilon m^2}$ 再撤去，因支撑有 $u$ 正下界可支配收敛。对小正 $p$，此式非零。两份磁迹都连续于 $p>0,k\in\mathbb R$，所以可选一份有限积分且磁迹非零的纤维。用[单磁输入判据](trace.md#结论)即得全阶共形。

## 点磁制备的精确系数

在 (2) 取 $\xi=\phi(1,-1,0)\Omega$，只按右楔内部同点的光滑逼近定义两份配对。两者分别有极限，因为 (6) 的中点式趋于
$$
            \zeta_{p,k}=c\,e^{-p-k^2/(4p)} g_{1/p},
                       \qquad g_t=e^{-tH}\gamma
$$
于原空间，支配收敛可用 $u,-v$ 的共同正下界。由 (5) 即得该极限。记 $g=g_1$。由伸缩，
$$
  g_{1/p}=p^{d/2}S_{-(\log p)/2}g,\qquad
     \frac{\|F_{b/p}(T)g_{1/p}\|^2}{\|g_{1/p}\|^2}
                  =\frac{\|F_b(T)g\|^2}{\|g\|^2}.
$$
在 (3) 的范数平方积分中，$k$ 的高斯积分给
$$
   \frac{\langle A_b\xi,J_{be^T}A_b\xi\rangle}
        {\langle A_b\xi,J_b A_b\xi\rangle}
       =(1+b\tau)^{-1/2}\frac{\|F_b(T)g\|^2}{\|g\|^2},
       \qquad
   \frac{D_T^0[\zeta]}{\|\zeta\|^2}
                       =\frac{\tau}{4}+\frac{D_T[g]}{\|g\|^2}.
$$
分母恒等于 $\|\zeta\|^2>0$。故点磁版 (2) 与[一条磁轨道的积分](../modulus/one.md#三个可以单独使用的输入)等价。此处只把点值用于分开的模配对，未给 $\xi$ 本身赋予 Hilbert 范数。
