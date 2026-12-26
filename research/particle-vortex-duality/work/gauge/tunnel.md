# 多列点表的横向切口与低能谱权

**研究推导，待复核。** 在[共同错位](shear.md#同一个复错位)的连续 GG 点词律中取 $k\ge2$，荷量 $b_1,\ldots,b_k$ 是任意固定非零整数。选 $0=u_1<u_2<\cdots<u_k=W$。底面上的点在横坐标 $(D u_i,y_i)$，另一面在时间 $r$，荷相反。$y_i$ 任意。仍用 $S(r,D)$ 表完整的正配对，$d\nu_D$ 为从两端各留 $a>0$ 的向量的总能量谱，故
$$
          S(r,D)=\int e^{-(r-2a)E}d\nu_D(E)
                                          \qquad (r>2a).
$$
用任一坐标轴传播，$m_l$ 是荷 $l$ 的谱底。记
$$
      n=\sum b_i,\quad m=m_n,\quad q_i=\sum_{j\le i}b_j,
      \qquad
      J_*=\sum_{i<k}(u_{i+1}-u_i)(m_{q_i}+m_{n-q_i}-m).
$$
$J_*$ 是每条竖直切口分出的两份质量之和超过整组谱底的部分，再按横向距离积分。按[谱加法](../mass/addition.md#结论)非负。此记号不指磁通流。

## 结论

给 $\tau>0$，设
$$
     \Phi(\tau,W)=
       \frac{2\tau}{\pi W}\arctan\sinh\frac{\pi W}{2\tau}.
$$
则
$$
 \boxed{\begin{aligned}
    \liminf_{D\to\infty}\frac{-\log S(\tau D,D)}D
                            &\ge \tau m+\Phi(\tau,W)\,J_*,\\
    \limsup_{D\to\infty}\frac{\log\nu_D([m,m+\epsilon])}D
                            &\le-\sup_{\tau>0}
                                   \{\Phi(\tau,W)J_*-\tau\epsilon\}.
 \end{aligned}}                                                     \tag{1}
$$
特别 $\Phi\uparrow1$ 当 $\tau\to\infty$，故第二行再送 $\epsilon\downarrow0$ 给上界 $-J_*$。若 $J_*>0$，对小 $\epsilon$ 上界可取
$$
                  -J_*+C J_*^{1/3}(W\epsilon)^{2/3},
$$
用 $\Phi=1-O(W^2/\tau^2)$ 及 $\tau\asymp(J_* W^2/\epsilon)^{1/3}$。对两列等高 $b,-b$，$J_*=2Wm_b$。其真空原子为 $S_b(WD)^2$，故第二行取 $\epsilon=0$ 的系数精确。对任意同号两列 $b,b$，系数为 $W(2m_b-m_{2b})$，给出[长时方差积分 (5)](release.md#只用两列的检验)检测的那一项。没有假设束缚能为零。

## 在两种排序间延拓

将每对点沿原时间一起平移 $u_i z$，所得函数记为 $F(z)$，$F(0)=S(r,D)$。所有下文的常数允许依赖整份固定表和 $\tau$，取 $r=\tau D$。沿横轴 $x$ 传播，依次读每一对点，由[横板界及速度一](shear.md#同一个复错位)，
$$
                         |F(z)|\le C,\qquad |\Im z|<D-C_0.          \tag{2}
$$
确实每一相邻传播的实长度是 $D(u_{i+1}-u_i)$ 减去固定板宽，虚平移为 $(u_{i+1}-u_i)\Im z$。沿原时间轴，另有
$$
      |F(z)|\le C\exp[-m r-J_*|\Re z|]
                \qquad(c_0\le|\Re z|\le R),\qquad
                       R=r/W-c_0 .                                \tag{3}
$$
$c_0>0$ 固定且足够大。对 $\Re z>0$，全部底面点先按序出现，再按相同次序出现全部顶面点。首尾两个过渡段相邻间隙 $(u_{i+1}-u_i)\Re z$ 对应的荷分别是 $q_i,n-q_i$，中段为长度 $r-W\Re z$ 的总荷传播。用固定正宽度单点板读各项，中间半群的虚时间部分为酉，扣去各板只损失有界长度。这给 (3)，反序同理。延拓同样在交域的实开集相合。可将各边略放宽，故下文在 (3) 的边上取值。

## 去掉两条窄带

在 (2) 的窄矩形 $|\Re z|<c_0,\ |\Im z|< D-C_0-1$ 上，按 $\log |F|$ 的次调和性有
$$
           \log |F(z)|\le -m r+C
                 \quad(|\Re z|\le c_0,\ |\Im z|\le D'),\qquad
             D'=D-C_0-1-\sqrt D .
$$
因为两条竖边已有该界，两水平边的调和测度在所述内区至多 $C e^{-c\sqrt D}$。后者用以当前虚高为中心、纵半高 $\sqrt D$ 的矩形内水平出界概率上控即可，常数也可由矩形的分离变量公式读出。

现在考虑竖条 $|\Re z|<R$，在其上下两端各删去 $|\Re z|\le c_0,\ |\Im z|\ge D'$ 的部分。设
$$
 U(z)=\frac{2R}{\pi}\Re\arccos\!
       \left(\frac{\cos(\pi z/(2R))}
                    {\cosh(\pi D'/(2R))}\right).
$$
用实参数 $0<v<1$ 时 $\arccos v\in(0,\pi/2)$ 的分支。条内余弦实部为正，越过实割线 $[1,\infty)$ 只可能在已删的虚轴射线上，故 $U$ 调和，$0\le U\le R$，在外侧竖边为 $R$。在删去的两窄带的边界上有 $U\le C\sqrt R$。

验证最后的界。取 $z$ 在窄带边缘，按对称取
$p=\pi|\Re z|/(2R)\le C/R,\ y=\pi|\Im z|/(2R)\ge d=\pi D'/(2R)$。
若反余弦的实部为 $\xi$，虚部绝对值为 $\eta$，则
$$
        \cos\xi\cosh\eta=\frac{\cos p\cosh y}{\cosh d}\ge\cos p,
       \qquad \tan\xi\tanh\eta=\tan p\tanh y\le C/R .
$$
若 $\xi\ge R^{-1/2}$，先由右式得 $\eta\le C R^{-1/2}$，再由左式得 $\xi\le C R^{-1/2}$。故两种情形均给所需的界。

在余下的域对
$$
                  \log |F(z)|+m r+J_* U(z)
$$
用最大值原理。外侧边由 (3) 有常数上界，内侧边由刚得的估计和 (3) 至多 $C(1+\sqrt R)$。在无穷远处只需函数对固定 $D$ 有上界，由 (3) 即可。可先减去 $\lambda\cos(\pi\Re z/(4R))\cosh(\pi\Im z/(4R))$ 截断无穷端，再令 $\lambda\downarrow0$。因此
$$
       -\log F(0)\ \ge\
         m r+J_*\,\frac{2R}{\pi}
             \arccos\frac1{\cosh(\pi D'/(2R))}-C(1+\sqrt R).
$$
除以 $D$，取极限即得 (1) 第一行。第二行由在所给能带上保留下界 $e^{-(r-2a)(m+\epsilon)}$ 及任取固定 $\tau$ 得到。

## 同一端表的低能限制

取 $k=2$，$W=1$。若 $m_{b_1}+m_{b_2}>m_n$，令 $\gamma=m_{b_1}+m_{b_2}-m_n$。对任一固定 $0<\epsilon<\gamma$，第二行右端严格负，因 $\Phi(\tau,1)/\tau\to1$ 于 $\tau\downarrow0$。更具体地，此端的变分上界为
$$
       -\gamma
            \sup_{v>0}\frac{\arctan(\sinh v)-
                              \pi\epsilon/(2\gamma)}v .
$$
特别，当 $\epsilon$ 从下趋于 $\gamma$，试 $v=\log(4\gamma/(\gamma-\epsilon))$ 就给
$-c(\gamma-\epsilon)/\log(4\gamma/(\gamma-\epsilon))$。此处谱权不作随 $D$ 的额外消去，端向量的范数平方在 $D\to\infty$ 有正常数极限，由[固定高度中性表聚类](../mass/addition.md#中性表聚类)。
