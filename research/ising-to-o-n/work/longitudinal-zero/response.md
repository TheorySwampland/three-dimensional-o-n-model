# 双窗比较保留的纵向平方项

取三维零场最近邻单位球面铁磁，$N\ge5$ 为任意有限整数，$0<\beta<\infty$ 固定。设 $\nu$ 是平移遍历 Gibbs 态，磁化为 $m e_X$，$m>0$。取正交横轴 $Y,Z$。记
$$
 K_{ij}=\nu(Y_iY_j),\qquad H_{ij}=\operatorname{Cov}_\nu(X_i,X_j),
 \qquad D_{ij}=K_{ij}-H_{ij},\qquad
 a=a_T,\qquad \rho=a_L/a .
$$
由[遍历态红外极限](../continuity/ergodic.md)和[严格纵横差](../embedding/association/gap.md)，$a>0$ 且 $0\le\rho<1$。对任意实有限支撑的 $b$ 写 $Y_b=\sum_j b_j Y_j$，其它下标同理。令
$$
 Q_i(b)=-\operatorname{Cov}_\nu(Y_iY_b,X_b).
$$
[非负轴场下的三点比较](../embedding/association/response.md)给出 $2m Q_i(b)\ge D_{ib}^2$。下面的改进允许 $b$ 有任意符号。

## 长波内积

令 $C_R=[-R,R]^3\cap\mathbb Z^3$，$I$ 为连续单位盒 $[-1,1]^3$ 上核 $1/(4\pi|x-y|)$ 的双重积分。对有界局部读数 $F$ 置
$$
 V_R(F)=R^{-5/2}\sum_{x\in C_R}(F\circ\tau_x-\nu F),\qquad
 ([F],[G])=I^{-1}\lim_R\nu(V_R(F)V_R(G)).
$$
取任一使全部局部 $L^2$ 内积收敛的共同子列。其存在由[块最大相关](../continuity/maximal.md)给出，每个固定窗上的二阶范数上界为 $C_{\rm 窗}\|F\|_{L^2(\nu)}$，故先对可数稠密族对角选取即可。将零范数子空间取商并完备化。固定平移不改变向量。记
$$
       x=[X_0],\qquad B_i(b)=[Y_iY_b],\qquad
       p_i(b)=\frac m a(x,B_i(b)).
$$
有 $\|x\|^2=\rho a$。根据[有界局部读数的横向极限](../continuity/observable.md)，$B_i(b)$ 是横向正交群不变向量，因为各个转动导数的均值为零。这里没有对不变读数假定高斯性。

## 定理

对上述任一共同子列，所有 $i,b$ 都满足
$$
 \boxed{\quad
 2m Q_i(b)\ \ge\ \frac{m^2}a\|B_i(b)\|^2+
                \frac{(D_{ib}-p_i(b))^2}{1-\rho}.
 \quad}                                                               \tag{1}
$$
特别地，若纵向振幅为正，则有
$$
 \boxed{\quad
 2m Q_i(b)\ \ge\ D_{ib}^2+
       \frac{(p_i(b)-\rho D_{ib})^2}{\rho(1-\rho)} .
 \quad}                                                               \tag{2}
$$
这是二次型序。与只在一个端点倾斜的比较相比，(1) 还控制两根横轴标号相乘后整个不变部分的长波。

## 两个相同的微观改动

固定 $t,u\in\mathbb R$。记
$$
 w=\frac{\exp(tY_b)}{\nu\exp(tY_b)},\qquad \nu_t=w\nu,\qquad
 U=Y_i+t u X_i,\qquad F=w(U-\nu_t U),\qquad J=w Z_i.
$$
有
$$
                  \|[F]\|^2\le(1+t^2u^2)\|[J]\|^2.                  \tag{3}
$$
事实上将两份相同的 $w$ 分别平移到 $r,s$，记角标表示这样的平移。对按 $w_rw_s$ 倾斜的态，在两个窗口分别测量 $U_r,U_s$。由[磁化方向的正场逼近](../continuity/face.md)及[余维二协方差支配](../ising-ii/lorentz.md#任意分量数的协方差支配)，其协方差至多为 $(1+t^2u^2)$ 乘同一态中的 $Z_{r+i}Z_{s+i}$ 均值。确实新增场全在 $X,Y$ 平面中，$Z$ 是未受场坐标，$Z$ 的共同反号使其新均值仍为零。固定所有改动后即可从有限图传递。

两边乘以 $\nu(w_rw_s)$ 后得到
$$
 \nu(F_rF_s)\le (1+t^2u^2)\nu(J_rJ_s)+
                \frac{\nu(F_r w_s)\nu(w_r F_s)}{\nu(w_rw_s)} .
$$
分母有固定的正下界。$\nu F=0$，所以由块最大相关，最后一项的绝对值至多为 $C_{t,u,i,b}/(1+|r-s|)^2$，有限个小间距用有界性吸收。对 $r,s\in C_R$ 求和乘 $R^{-5}$，误差为 $O_{t,u,i,b}(1/R)$。这证明了 (3)，无需对间距和 $b$ 的直径作同时极限。

## 在零点展开

取 $D_Y Y=X,D_Y X=-Y$ 的共同转动导数，$D_Z$ 同理。令 $P$ 是在保持磁化方向的群上平均的正交投影。由[横向极限](../continuity/observable.md)及各坐标反号，
$$
 \|[F]\|^2=\|[PF]\|^2+\frac a{m^2}(\nu D_Y F)^2,\qquad
 \|[J]\|^2=\frac a{m^2}(\nu D_Z J)^2 .
$$
记 $m_i(t)=\nu_t X_i$。直接微分得
$$
 \begin{aligned}
 \nu D_Z J&=m_i(t),\\
 \nu D_Y F&=m_i(t)-tu\,\nu_t Y_i+
                 t\operatorname{Cov}_{\nu_t}(U,X_b)\\
            &=m_i(t)-t^2\big(Q_i(b)+u D_{ib}\big)+o(t^2),\\
 [PF]&=t\big(B_i(b)+u x\big)+O(t^2).
 \end{aligned}
$$
第二式用 $\nu_t Y_i=tK_{ib}+O(t^3)$，以及 $\operatorname{Cov}_{\nu_t}(Y_i,X_b)$ 在零点的导数 $-Q_i(b)$。第三式在固定窗上一致展开再用二阶范数界即可。$m_i(t)$ 的二阶变化在 (3) 两边同号相消。以 $t^2$ 相除并令 $t\to0$，得到
$$
       2m Q_i(b)\ge \frac{m^2}a\|B_i(b)+u x\|^2
                            -2muD_{ib}-m^2u^2 .
$$
关于 $u$ 取最大值给 (1)。若 $\rho>0$，以
$m^2\|B_i(b)\|^2/a\ge p_i(b)^2/\rho$ 代入并配方即得 (2)。

## 固定窗与远窗的交叉项

写 $Q_i(b,c)$ 为 $Q_i$ 的对称极化。取
$$
 d_R(k)=\frac{|C_R\cap(C_R+k)|}{I R^5}.
$$
沿同一子列，当 $b$ 固定时有
$$
 \begin{aligned}
 K_{i d_R}&\longrightarrow a,\qquad
 D_{i d_R}\longrightarrow a(1-\rho),\\
 2m Q_i(b,d_R)&\longrightarrow a(D_{ib}-p_i(b)).
 \end{aligned}                                                         \tag{4}
$$
事实上对任意固定局部 $F,G$，有 $\sum_k d_R(k)\operatorname{Cov}(F,G\circ\tau_k)\to([F],[G])$。在 $2Q_i(b,d_R)$ 中，第一项 $-\operatorname{Cov}(Y_iY_b,X_{d_R})$ 趋于 $-a p_i(b)/m$。第二项是
$-\nu(Y_i(X_b-\nu X_b)Y_{d_R})$，按横向极限趋于 $aD_{ib}/m$，因为 $\nu D_Y(Y_i(X_b-\nu X_b))=H_{ib}-K_{ib}$。

定义半正定型
$$
 E_i(b,c)=2m Q_i(b,c)-\frac{p_i(b)p_i(c)}\rho
            -\frac{(D_{ib}-p_i(b))(D_{ic}-p_i(c))}{1-\rho}
                   \qquad(\rho>0).
$$
由 (4)，对每个固定 $b$，
$$
 E_i(b,d_R)=
   \frac{\rho D_{ib}-p_i(b)}{\rho(1-\rho)}\,p_i(d_R)+o_b(1).              \tag{5}
$$
此式先确定共同子列上的长波内积，再取同一子列的远窗。它未断言 $p_i(d_R)$ 有极限。特别地，如果有一列 $|p_i(d_R)|$ 一致离零且 $E_i(d_R,d_R)=o(p_i(d_R)^2)$，则半正定型的 Cauchy 不等式迫使 $p_i(b)=\rho D_{ib}$ 对所有固定 $b$ 成立。仅凭 (1)–(5) 尚未证明这一条件，也未排除 $\rho>0$。

## 保留端点均值

由[端点均值的球面支配 (2)](chord.md#有限图)，(3) 可加强为
$$
  \|[F]\|^2\le\sqrt{(1+t^2 u^2)(1+t^2u^2-(\nu_t U)^2)}\,\|[J]\|^2 .
$$
确实在两个窗口共同的倾斜态下，第一窗口的 $U$ 均值只比 $\nu_t U$ 相差 $O_{t,u,i,b}(1/(1+|r-s|))$。固定 $t,u$ 时 $|\nu_t U|<\sqrt{1+t^2u^2}$，故足够远时均值系数的误差也为这一阶。它还乘了 $\nu(J_rJ_s)=O_{t,u,i,b}(1/(1+|r-s|))$，故可与 (3) 证明中的其余误差一同略去。

因此在最后一个优化中，右端还可加上 $m^2(K_{ib}+mu)^2/2$。记 $v=m^2/2$。若 $\rho>0$，再对 $B_i(b)$ 作沿 $x$ 的正交投影，得到
$$
 \begin{aligned}
  2mQ_i(b)
  &\ge\frac{p_i(b)^2}{\rho}+v K_{ib}^2
              +\frac{(D_{ib}-p_i(b)-vK_{ib})^2}{1-\rho-v}\\
  &=D_{ib}^2+\frac{v}{1-v} H_{ib}^2
       +\frac{1-v}{\rho(1-\rho-v)}
          \left(p_i(b)-\frac{\rho(D_{ib}-vK_{ib})}{1-v}\right)^2.
 \end{aligned}                                                       \tag{6}
$$
分母严格为正，因为 $\rho\le\sqrt{1-m^2}<1-m^2/2$。其中一项的系数与[有限图 (4)](chord.md#两个横向源的导数)有别，(6) 同时保留了双窗所见的 $p_i(b)$。
