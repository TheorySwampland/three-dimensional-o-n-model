# 两枚分离光面磁窗的一同变换

**研究推导，待复核。** 沿用[两窗的能带界](band.md)和[光面点的共同图域](boundary.md)。取 $1/2<\Delta<3/4$，这在三维自由 XY 的 $\beta_\chi$ 上由[全格距弱极限 W](../normalization.md#标度和指数)保证。仍记 $U_h=e^{-iP_h}$，$P=P_u,\ p=P_v,\ Q=\widehat Q$。

## 结论

记 $X(f)$ 为 $u=0$ 上按实光滑紧支 $f(v,y)$ 涂抹的任一磁分量。取 $f,g$ 的横向支撑有正间隔。对任意光滑、二阶导数有界的实函数 $h$ 置
$$
               f_h(v,y)=f(v+h(y),y),\qquad
               g_h(v,y)=g(v+h(y),y).
$$
则对任意 $\psi,\chi\in\mathcal D$，
$$
 \boxed{\quad
   \langle U_h^*\psi,X(f)X(g) U_h^*\chi\rangle
             =\langle\psi,X(f_h)X(g_h)\chi\rangle .
 \quad}                                                               \tag{1}
$$
这里两枚 $X$ 的磁分量可以不同。乘积按[横向分离的极限](band.md#结论)读取。单枚场在该面上只给连续形式，故 (1) 不能由两个[单点公式](boundary.md#结论)直接相乘。

## 两侧分别制备

先令 $h$ 有界，$f$ 支在 $v<0$，$g$ 支在 $v>0$。取实紧支 Gevrey 窗 $a(r),b(c)$，积分一，$a$ 支在 $r>0$。给定一个横向中心 $\eta$，按 $a(r)b(c)f(v,\eta)\,dr\,dc\,dv$ 将第一枚磁场放在
$$
                        (\epsilon r,v,\eta+\sqrt\epsilon\,c),
$$
记为 $X_{\epsilon,\eta}$。第二枚同样放在 $(-\epsilon r,v,\zeta+\sqrt\epsilon\,c)$，用 $g(v,\zeta)$，记为 $Y_{\epsilon,\zeta}$。可以先让 $f,g$ 也是 Gevrey 测试。第一枚隶属右楔，第二枚隶属左楔。

写 $\alpha_h$ 为 $U_h$ 的共轭作用，$l_\eta,l_\zeta$ 为 $h$ 的两条切线。取固定 $K>\|h\|_\infty+1$，$W_c=\{u>0,v<-c\}$。由[光面切口的序](../action/horizon.md#结论)，$\alpha_h X_{\epsilon,\eta}$ 隶属 $M(W_{-K})$，$\alpha_h Y_{\epsilon,\zeta}$ 隶属 $M(W_K)'$。两片的切线像也有各自的同一包含，因为切线只在所选磁窗的收缩支撑上使用。故可取不同的有界制备
$$
           \psi=A\Omega,\quad A\in M(W_{-K})',\qquad
           \chi=B\Omega,\quad B\in M(W_K).
$$
两类向量各自限制在 $\mathcal D$ 内都按图范数稠密。对第一类这是[反楔图核](boundary.md#反楔有界制备在图范数稠密)经 $v$ 平移；对第二类在同一证明中反转两根平移和 $Q$ 的平滑参数符号，所有图范数估计不变。

在第一枚场上将 $A$ 移到左面，在第二枚场上将 $B$ 移到左面。[真空单窗估计 (1)](../action/contact.md#向光面缩窗)给
$$
 \begin{aligned}
    \|(\alpha_h X_{\epsilon,\eta}-\alpha_{l_\eta}X_{\epsilon,\eta})\psi\|
                   &\le C\|A\|\epsilon^{1-\Delta/2},\\
    \|(\alpha_h Y_{\epsilon,\zeta}-\alpha_{l_\zeta}Y_{\epsilon,\zeta})\chi\|
                   &\le C\|B\|\epsilon^{1-\Delta/2}.
 \end{aligned}
$$
常数在所有中心上一致，因为缩放前的紧支测试有共同的任意阶导数界。四个向量各自范数至多 $C\epsilon^{-\Delta/2}$，乘相应制备范数。因此
$$
  \left|\langle\alpha_h X_{\epsilon,\eta}\psi,
                          \alpha_h Y_{\epsilon,\zeta}\chi\rangle
     -\langle\alpha_{l_\eta}X_{\epsilon,\eta}\psi,
                          \alpha_{l_\zeta}Y_{\epsilon,\zeta}\chi\rangle\right|
          \le C\|A\|\|B\|\epsilon^{1-\Delta}.                         \tag{2}
$$
这里用的是两次单窗误差，并未要求同一个有界制备位于两枚像的共同对侧。

## 积分中心与去掉缩窗

先说明固定光滑时空涂抹的场从 $\mathcal D_0$ 连续到 Hilbert 空间。将两端的 $P,p$ 都分成单位带，编号为 $(m,j),(n,k)$。由[光向滤波前的界 (1)](band.md#一次读数及光向滤波)的证明，对 $u,v$ 都作积分分部，块范数至多
$$
 C_N(1+m+n)^{\Delta/2}(1+j+k)^{\Delta/2}
                    (1+|m-n|+|j-k|)^{-N}.
$$
将输入除以 $((1+n)(1+k))^{1/2}$ 后行列和一致有界。用有限能量截断及闭性，通常的自伴 Gevrey 场在此域上正是这个连续延伸。因此 (2) 中的两个内积都能先对 $\eta,\zeta$ 积分。左项撤去共同的酉后，是 $U_h^*\psi,U_h^*\chi$ 上两枚时空涂抹的乘积读数。右项的切线变换也是普通场的涂抹。两边的 $u$ 窗均未改动。

具体地，固定 $r,c$，第一枚的切线像为
$$
  \left(\epsilon r,\,
     v-h(\eta)-\sqrt\epsilon\,c h'(\eta)
                      +\epsilon r h'(\eta)^2/4,\,
      \eta+\sqrt\epsilon\,c-\epsilon r h'(\eta)/2\right).
$$
新横坐标关于 $\eta$ 的导数为 $1-\epsilon r h''(\eta)/2$，充分小的 $\epsilon$ 下有统一正下界。在中心积分后，$f(v,\eta)\,dv\,d\eta$ 的推出密度在光滑紧支拓扑趋于 $f_h$，并对 $r,c$ 一致。第二枚用 $-r$ 代替 $r$，趋于 $g_h$。未变换的两枚同理趋于 $f,g$。这些密度保留共同的横向支撑间隙。因此由[两窗连续性](band.md#结论)及 $\epsilon^{1-\Delta}\to0$ 得 (1)。再由两种制备的稠密性和 $U_h^*$ 在图域上的有界性推广到全部 $\psi,\chi$，并用紧支 Gevrey 逼近去掉测试的 Gevrey 条件。

## 撤去辅助限制

取 $h_n=h\chi_0(\cdot/n)$，$\chi_0$ 光滑紧支且在零附近为一。则 $h_n'$ 有共同的一次增长上界，$h_n$ 有共同的二次增长上界。在 $\mathcal D$ 中 $U_{h_n}^*\xi\to U_h^*\xi$。确实由光面测度的二阶矩先有原空间以及 $p,Q$ 加权项的收敛。令 $w=(1+p)^{1/2}U_h^*\xi$，还需对 $V_n=U_{h_n}^*U_h$ 证明 $P^{1/2}V_nw\to P^{1/2}w$。由[能量上界 (3)](../action/speed.md#延至连续折线)，
$$
       P[V_nw]^{1/2}\le P[w]^{1/2}
            +\tfrac12\langle w,P_{(h_n'-h')^2}w\rangle^{1/2}.
$$
对这里的剖面差可先作光滑紧支截断，再用原空间强收敛、能量的下半连续性及二阶矩支配收敛。同样的支配收敛使最后一项趋零。闭性给弱收敛，范数因而也收敛。故 (1) 可以对 $h_n$ 取极限。

最后将 $f,g$ 的横向支撑各自分成小区间，使任一对分别来自两窗的区间的凸包互离。逐对选仿射函数 $b$，在第一区间充分大、在第二区间充分小，于是 $f_b$ 在 $v<0$，$g_b$ 在 $v>0$。对仿射剖面本身，(1) 在任意 $v$ 支撑下已由普通 Poincaré 变换成立。可先在时空涂抹上作该变换，再如上一节用两窗连续性取极限。因 $U_b$ 保持图域且与 $U_h$ 对易，对 $f_b,g_b$ 用已证公式后共轭回去，即得任意紧支窗的 (1)。

这个等式给出同一光面上两枚磁插入的一同作用。它没有给正距离离开光面的插入，也没有把相乘前的两个单场解释为 Hilbert 空间上的光面算子。
