# 一访余量与单格点直接桥

**研究推导，待复核。** 采用[高根切口与一枚格点二荷](../returnpath/point.md#设置与记号)的三维零场最近邻单位球面、固定有限 $N\ge3$、偶周期磁化率端点及该温度的周期热力学极限、W 和 $3/2<\rho<2$ 宽二荷纪录的磁链共同子列。先热力学后格距。下文也使用该页的加权聚点。在 $z_x^2$ 算子中加一枚带任意实系数的一阶导数，使 Rayleigh 比较多出一个等式。

## 比较对象

主桥 $w\to F$，用光滑体窗，$G(F,F)=1$。在真实停法选中的未结束前缀，活动点 $i$、当前图 $q$，$h=V_q(i,F)$，$d=(V_q(F,F)-1)_+$。只计 $d\ge\delta>0$。$V$ 是单实色二点，$X,Y$ 各乘 $\sqrt2$ 并含实际半径，$z=(X+\mathrm iY)/\sqrt2$。从 $i$ 读至 $F$ 的末图为 $p$，格点 $x$ 上实际时间为 $T_x$，条件期望记为 $\mathbb E_\omega$，终点为 $I$，$L(b)=V_q(i,b)/h$。

对一枚真格点 $x$ 写
$$
 \begin{aligned}
    B_x(b,b)&=\tfrac12\langle z_x^2\bar z_b^2\rangle_q,&
    C_x(b,b)&=\tfrac12\mathbb E_\omega\langle z_x^2\bar z_b^2\rangle_p,&
    m_x(b)&=\mathbb E_\omega[T_x b_I/F_I],\\
    U_x&=B_x(F,F)+C_x(F,F)+m_x(F),&
    k_x&=V_q(i,x)/h,&
    A_x&=V_q(x,F)+k_x .
 \end{aligned}
$$
给出 $q$ 后，另用 $\mathbb E^q_{ix}$ 表单独从 $i$ 读到 $x$ 并按 $V_q(i,x)$ 归一的期望，末图记 $p_x$。写
$$
     M_x=\mathbb E_\omega V_p(x,F),\qquad
     D_x=k_x\big(\mathbb E^q_{ix} V_{p_x}(F,F)-1\big).
$$
直接桥没有质量时 $D_x=0$。即使这个期望很大，仍有
$$
        0\le M_x\le V_q(x,F),\qquad
       -k_x\le M_x+D_x\le V_q(x,F)+d k_x .
$$
第一项是[双窗缺口](../returnpath/drift.md#结论)。第二项的上界由
$$
     \langle\bar z_i z_x z_F \bar z_F\rangle_q/h
                           =M_x+k_x+D_x
                           \le V_q(x,F)+k_x V_q(F,F)
$$
的异号配对上界。

在定标紧盒内按 $U_x/m_R$ 加权，$m_R=R^3 b_R$。在[逐点两类 (2)](../returnpath/point.md#结论)的聚点中再取
$$
    (B,C,m)=\lim(B_x,C_x,m_x)/U_x,\qquad
    (r,K,\rho,\Lambda)=
         \lim(V_q(x,F),k_x,M_x,M_x+D_x)/A_x .
$$
零权位置丢掉。$B,C,m$ 在任意固定有限组 $[0,F]$ 内光滑子窗及其线性张成上使用，包含 $F$。记号 $d,L$ 也用于相应极限。

## 结论

只需再检验 $C(F,F)=0$ 的部分，此时 $C$ 恒为零。写
$$
       R(b)=\lim V_q(x,b)/A_x,\qquad
       J(b,b)=\lim\mathbb E_\omega[(b_I/F_I)V_p(x,b)]/A_x .
$$
测试表内的比值均按同窗的正项支配，故可取共同极限。$R(F)=r$，$J(F,F)=\rho$。存在实线性式 $\lambda$，$\lambda(F)=\Lambda$，使几乎每份读数上对全部实 $b$ 有
$$
 \boxed{\begin{aligned}
     \lambda(b) B(b,b)&=2d\,m(b) J(b,b),\\
     \big(R(b)-dK L(b)-\lambda(b)\big)^2
                    &\le4dK\big(L(b)\lambda(b)-J(b,b)\big).
 \end{aligned}}                                                     \tag{1}
$$
特别地，
$$
      \boxed{\quad
        B(F,F)\Lambda=2d\,\rho m(F),\qquad
           (r-dK-\Lambda)^2\le4dK(\Lambda-\rho).
               \quad}                                               \tag{2}
$$
所以 $\Lambda\ge\rho$，$K=0$ 时由 $r=1,\ \rho\le1$ 同样成立。若 $\Lambda=\rho>0$，即得 $B(F,F)=2d\,m(F)$。若 $r=0$，有 $\rho=0,K=1,\Lambda=d$，故 $B(F,F)=0,m(F)=1$。此支尚未由 (2) 排除。

## 一阶插入

记 $E=e^{z_a+\bar z_b}$，$u=L(a), v=L(b)$。在上述加权聚点上，
$$
 \begin{aligned}
  e^{-G(a,b)}\langle E\rangle_q &\to1+d u v,\\
  e^{-G(a,b)}\langle z_i E\rangle_q/h &\to v,\qquad
        e^{-G(a,b)}\langle\bar z_i E\rangle_q/h\to u .
 \end{aligned}                                                      \tag{3}
$$
还可将一枚 $z_x$ 插到各行，
$$
 \begin{aligned}
     e^{-G(a,b)}\langle z_x E\rangle_q/A_x
                 &\longrightarrow R(b)+P(a;b,b),\\
     e^{-G(a,b)}\langle z_i z_x E\rangle_q/(h A_x)
                 &\longrightarrow J(b,b),\\
     e^{-G(a,b)}\langle\bar z_i z_x E\rangle_q/(h A_x)
                 &\longrightarrow K+L(a)\lambda(b).
 \end{aligned}                                                      \tag{4}
$$
$P$ 的双次数为 $(1,2)$。第三行在 $a=b=F$ 的一次一次系数在去掉指数后恰是 $\lim(M_x+D_x)/A_x$。第二行只须读取两枚同号活动腿接向磁窗的最低项，先开 $i\to b$，再开 $x\to b$ 就是 $J$。

这里 (3) 及 (4) 的交错和系数取限沿[格点系数极限](../returnpath/point.md#格点系数极限)。具体地，对 $a,b$ 在 $F$ 附近，将两列同时乘 $\xi$，在变量 $\xi^2$ 中取根参数。第一行在原表一根以后加一枚正荷，原点阶数增加，故至多保留一根。第二行先添活动腿使原表一根消失，再添同号腿不能增根。第三行先添活动腿，再添相反号的一根，原点阶数下降一，至多新添一根。每行所需的最低项及其后的第一项都可控。对第一行，最低项为 $R$，下一项只多一个 $V_q(F,F)$ 倍的上界，按同号抽对。对第二、三行所需的上界已在上节给出。由系数正性放大到 $C_0 F$，可先取共同的复紧集极限，再由开集确定全部方向。

第三行如此先得到 $K+\mathcal L(a,b)$，其中 $\mathcal L$ 双线性。因这一行是从 $\bar z_i$ 活动腿再作一次 $z_x$ 偏导，在两列实部非负的源上有
$$
           \Re\big[(K+\mathcal L(a,b))\overline{L(a)}\big]\ge0
$$
由[实部比较 (3)](../largefield/subset.md#换接和两种号)。令 $a$ 在 $F$ 的小复邻域，$b=t e^{\mathrm i\theta} b_0$，$b_0$ 在 $F$ 的实邻域，$|\theta|<\pi/2$。除以 $t$ 令 $t\to\infty$，得 $\mathcal L(a,b_0)/L(a)$ 实非负，故沿 $a$ 为常数。这给出末行分解。特别 $\lambda$ 在非负窗上非负，用任意非负 $b_0$ 的同样比较即可。

## 一阶和二阶同时使用

在 $z_x$ 的源位增添 $\mathrm i p z_x$，对所有源作纯虚旋转。在实稳定多项式逼近上施算子
$$
              1+\frac{c}{A_x}\partial_p-\frac{t}{U_x}\partial_p^2,
                        \qquad c\in\mathbb R,\quad t\ge0.
$$
它分成两个实一阶算子，因而保实稳定。然后令 $p=0$。用[逐处二阶插入 (4)–(5)](../returnpath/point.md#格点系数极限)，当 $C=0$ 时，带一个 $z_x^2/U_x$ 的三行去指数余因子依次是 $B(b,b),0,2m(b)$。合并 (3)–(4) 得纯虚旋转后的配分及两份活动偏导在去指数及规范以后的极限
$$
 \begin{aligned}
    Z &=1-duv-c R(b)+cP(a;b,b)-tB(b,b),\\
   -Y_+&=-v+cJ(b,b),\\
   -Y_-&=-u-c K+cu\lambda(b)-2t m(b).
 \end{aligned}                                                       \tag{5}
$$

令 $\partial$ 是正源 $a$ 中一枚非负方向 $g$ 的导数，Rayleigh 不等式给出
$$
                  Z\partial Y_\pm-Y_\pm\partial Z\ge0
$$
对所有实 $a,b,c$、$t\ge0$ 成立。共同指数及其导数抵消。先用正号，
$$
        (v-cJ(b,b))(d L(g)v-cP(g;b,b))\ge0.
$$
$c$ 可取任意实数，两因子在 $v\ne0$ 时必须成比例，允许同时为常数。因此
$$
                        P(a;b,b)=d L(a)J(b,b).
$$
由 $b$ 的多项式恒等式及 $g$ 的线性延拓得到全式。再取负号及 $g=F$，
$$
       \big(1-c\lambda(b)\big)\big(1-cR(b)-tB(b,b)\big)
              +d\big(v-cJ(b,b)\big)\big(cK+2t m(b)\big)\ge0 .
$$
此式中 $t$ 的一次系数必须非负，即
$$
        2d v m(b)-B(b,b)
                 +c\big\{\lambda(b)B(b,b)-2d J(b,b)m(b)\big\}
                    \ge0 .
$$
$c$ 可任取，得 (1) 首式。常数项作为 $c$ 的二次式也必非负，用判别式得 (1) 次式。

## 余路极点

记 $m$ 在某些非负子窗上相对 $L$ 的比值无界。若 $\lambda$ 不是 $m$ 的倍数，则必有
$$
                         B(b,b)=2d L(b)m(b)                         \tag{6}
$$
对全部实 $b$ 成立。确实在 (1) 首式中 $m$ 整除右边，故整除 $B$。于是非负二次型 $2d L m-B$ 只能是 $\gamma m^2$，$\gamma\ge0$。在非负子窗上 $B\ge0$，用比值无界得 $\gamma=0$。对可数张测试表，先取含两枚见证 $\lambda,m$ 不平行的窗的有限张表，再逐张增添，系数相容即可。

特别若 $x/R\to z$ 位于 $\{F>0\}$，$m(b)$ 是 $p_b(z)=(G*b)(z)$ 的正倍数，$L(b)$ 受 $C_0\int b$ 控制于此点邻域的非负子窗，则可取收缩至 $z$ 的光滑子窗实现比值无界，见[真实时间点的极点](../returnpath/pole.md)。此时若 (6) 失效，只能有 $\lambda$ 与 $m$ 成比例，包含 $\lambda=0$。
