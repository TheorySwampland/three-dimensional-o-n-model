# 原格散度在完整物理空间给出维三态的梯度

**研究推导，待复核。** 三维临界自由 XY，固定任一伸缩不动磁聚点 $P$，采用[完整物理径向谱](../copy/physical.md)，$D$ 作用在物理空间 $\mathcal K$，磁子空间为 $\mathcal H$，相应正交投影为 $p_{\rm mag}$。$P_i$ 是[欧氏平移升算子](../copy/cylinder.md#生成元)，包括第零坐标即时间。保留[原格散度峰](../copy/peak.md#结论)的记号
$$
    A_R=m_{\lfloor R\rfloor}(\mathcal V_R),\qquad
    H_\nu(t)=\sup_{u\ge t_0}e^{-\nu|u-t|}A_{e^u},
       \qquad \rho(t)=e^{-t^\xi}.
$$
本页只在磁分量上使用原格立方对称的标量筛选。

## 结论

取 $t_n\to\infty,R_n=e^{t_n}$ 且 $Y_{t_n}\to P$。令 $\nu>0$ 充分小，使[格长速度上盖](../copy/speed.md#实际磁坐标)成立且**物理**谱在 $[4-\nu,4+\nu]$ 内至多含四。取任一数列 $c_n>0$ 有
$$
   H_\nu(t_n)\le C c_n,\qquad
   \rho(t_n)^\delta/c_n\longrightarrow0\quad(\delta>0).
$$
可沿一份自由超滤同时读取下列结论。令 $X_{n,i}=\mathcal V_{R_n;i}/c_n$，$\Psi_s$ 表将插入移至欧氏时间 $s>0$ 后向零面预测，在极限按[热板真空向量](../fixed/board.md#结论)的右槽坐标读取。则有 $z\in\mathbf1_{\{3\}}(D)\mathcal K$ 使
$$
 \boxed{\begin{aligned}
    [\Psi_s(X_{n,i})]&=s^{-4}L_{2s}e^{-C_{\rm p}}P_i z
                                                    &&(s>0),\\
    c_n^{-1}\left.\partial_t G_{e^t}(\mathbf x)\right|_{t=t_n+u}
                     &\ \longrightarrow
                   \mathcal V_P(-3p_{\rm mag}z)(\mathbf x)
                                                    &&(|u|\le M).
 \end{aligned}}                                                     \tag{1}
$$
$L_r$ 表物理长度伸缩，$C_{\rm p}$ 为时间能量的反演。第二式按固定任意 $M$ 和互离位置紧集一致，$G_R$ 取单位距二点归一。$p_{\rm mag}z$ 为实、内部及全立方不变的磁标量初级态。若 $\liminf A_{R_n}/c_n>0$，则 $z\ne0$。这里**没有**假定 $\mathcal K=\mathcal H$。

特别是，当
$$
                  \boxed{\quad
  \mathbf1_{\{3\}}(D)\mathcal K\subset\mathcal H
                       \quad}                                      \tag{2}
$$
时，[原格峰分类与磁检测](../copy/peak.md#结论)的全部结论成立。允许额外荷低于或高于三，只排除了其三次本征态。

## 各半径的完整向量

固定 $r>0$。由[各壁上盖 (3)](../copy/speed.md#相对尺寸上的两份预测)，
$$
           \limsup_n m_{\lfloor rR_n\rfloor}(X_{n,i})
                   \le C r^{-4}\max(r^\nu,r^{-\nu}) .
$$
$X_{n,i}$ 的物理支撑趋零。在[完整原格径向展开 (2)](../pairball/radial.md#结论)取 $b=r/B$，沿同一份超滤得到
$$
 [\Psi_s(X_{n,i})]=L_{2s}e^{-C_{\rm p}}(r/s)^D x_i(r),
       \qquad \|x_i(r)\|\le C' r^{-4}\max(r^\nu,r^{-\nu})
          \qquad(s\ge r).
$$
该页把插入放在负时间并取共轭，这里对其使用时间反射共轭的插入，正好得到所写右槽。可将 $R_n$ 在物理单位中换成最近整数，控制壁半径时略放大固定倍数即可。由 $e^{-C_{\rm p}}$ 单射，$x_i(s)=(r/s)^D x_i(r)$。在每个有界谱带逐级令 $r\to0$ 或 $r\to\infty$，故 $x_i(r)=r^{-4} w_i$，$D w_i=4w_i$。

同一公式允许 $s_n\to s>0$ 的镜距列。确实从较小固定镜距起，剩余热步在正紧段对时间连续，取整误差同样消失。若所有 $w_i$ 都为零，各个固定正镜距闭区间上的反射范数沿超滤一致趋零，可取逐格达到最大值的镜距再取其超极限。按[单镜至整壁 (11)](../screen/crossbox.md#任意幂的传递)从半径 $r$ 到一取幂六，
$$
                    \lim_{\mathscr U} A_{R_n}/c_n\le C r^{2-\nu}
                              \qquad(0<r<1/4).
$$
因此所列峰条件给 $w\ne0$。

## 在完整空间取旋度

取 $s>0$，只在 $(s,0,0)$ 的充分小固定邻域变动插入位置 $y=(\tau,u)$。用 $T(u)$ 表空间平移酉。向零面预测的超极限正是
$$
                        T(u)\xi_\tau(w_i),\qquad
                 \xi_\tau(w)=e^{-\tau H}\phi_w(0)\Omega .
$$
这里用[热板公式 (2)](../fixed/board.md#结论)和真实平移。局部一致性可由半距热步后的[位置差估计 (5)](../copy/stress.md#格差与单镜的基本估计)直接得到，故格和可在向量范数下传给积分。具体地，先用固定有限小胞的中心近似所有平移向量，Lipschitz 常数由半距范数与 $s$ 控制。过超滤后再送胞宽至零。

对于上述邻域内任一无散 $v=\operatorname{curl}U$，按[整壁无散式 (1)](curl.md#结论)在该邻域的单位中估计，取邻域小到相应的 $16$ 倍壁距零面仍有该壁半径的 $16$ 倍以上。由[自由壁到整面 (1)](../pairball/purify.md#结论)得
$$
             \int\sum_i v_i(y)T(u)\xi_\tau(w_i)\,d^3y=0 .
$$
确实换单位只付固定因子与 $O_s(h^\epsilon)$，$h=\zeta_{R_n}$ 的任一固定正幂除以 $c_n$ 仍趋零。此处取整平移时可将测试的中心平移到最近格点，用统一的 $C^5$ 界，随后按所述 Lipschitz 估计复原测试位置。

于是 $\partial_j(T(u)\xi_\tau(w_i))=\partial_i(T(u)\xi_\tau(w_j))$。由[物理点场后裔 (2)](../copy/covariant.md#结论)及[欧氏生成元 (1)](../copy/cylinder.md#生成元)，在 $u=0$ 处这就是
$$
             \xi_\tau(P_j w_i)=\xi_\tau(P_i w_j).
$$
时间指标使用 $P_0=i j(h_{\rm time})$，因为欧氏时间 $\tau$ 对应实时间 $i\tau$。可先在真空热向量上对有限带测试作弱导数，时间正隙和空间平移谱锥给强导数。按热板公式在能量五上单射，得 $P_j w_i=P_i w_j$。

[四次层旋度恒等式](../copy/peak.md#旋度和径向代数)的正交分解仅使用球面交换式、各层转动和幺正界，因而在[物理有限带](../copy/cylinder.md#生成元)上逐字适用，给唯一 $z\in\mathbf1_{\{3\}}(D)\mathcal K$ 使 $w_i=P_i z$。这里非磁的低态也允许存在。直接核算时，从 $w$ 减去三次层梯度的正交投影得到 $u$，则 $\sum K_i u_i=0$。由旋度和交换式有
$$
             (\textstyle\sum_i P_i K_i+16)u_j
                                =-2\sum_i M_{ij}u_i .
$$
能量四的每个转动分量范数至多四，矩阵右侧范数至多 $16\|u\|$。故 $K_i u_j=0$ 对所有 $i,j$ 成立。此时只剩初级，自旋至多三，右侧常数可降至十二，迫使 $u=0$。

## 返回磁响应

仍用[原格峰分类的磁配对部分](../copy/peak.md#先用全部半径的真球面)，它只使用[自由壁传给磁球面 (1)](../copy/relay.md#自由壁和径向态)，没有用到物理等于磁。于是磁分离配对给一组纯磁四次态 $w_i^{\rm mag}$。它们等于 $p_{\rm mag}w_i$。在时间轴上先用左测严格在负时间的磁柱，或取互离磁点词，第一种读取由前面的整面向量给出，第二种读取由磁球面态给出。两者都是该有序欧氏核，球面态在正时间 $s$ 的真空热向量为 $\xi_s(w_i^{\rm mag})$，见[物理欧氏场](../copy/euclidean.md#结论)。左测磁词反射向量在 $\mathcal H$ 内稠密，且 $\mathcal H$ 约化平移、反演及全部物理共形作用，故 $\xi_s(w_i^{\rm mag})=\xi_s(p_{\rm mag}w_i)$，由单射性即得断言。因升算子保持两部分，磁侧原函数恰为 $p_{\rm mag}z$。由[原格实性与立方筛选](../copy/peak.md#旋度和径向代数)，它为实对称标量初级态。固定时间偏移和全部磁速度再按[格长响应的接口](../copy/speed.md#归一极限的接口)即得 (1) 第二行。

若要把超滤表述换成子列表述，只对磁配对和固定读数取可数稠密测试及有限对角列，再用紧集一致性。特别 (2) 下任一峰都有固定磁矩检测，因 [M58](../modulus/detect.md) 对上述磁标量响应单射。
