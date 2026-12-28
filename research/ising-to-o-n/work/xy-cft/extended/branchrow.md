# 预读输出的一枚局部编号后，真条件行仍可选任意固定阶参考

**原格推导，待复核。** 三维临界零场自由 XY。采用[条件核的任意阶秩逼近 (1)](../surplus/row.md#条件联合律)及[整补两孔](../clock/defect.md#一端是整个外部)的几何。先说明一条一般事实。所有密度都相对于同一份指定的输出底测度。行的总变差用 $L^1$ 范数。

## 将输出编号加到输入

给定本圈 $J=j$。输入 $S$ 的律为 $\lambda_j$，输出 $X$ 的真条件行为 $K_j(s,dx)$。设每个 $k$ 均有可测的有号行近似 $K_j^{(k)}$，逐 $j$ 的秩至多 $k$，且对任意 $N>0$
$$
             E\|K_J(S,\cdot)-K_J^{(k)}(S,\cdot)\|_1
                                      \le C_N k^{-N}.                \tag{1}
$$
可对输出取密度；若原先只对真条件联合律有秩逼近，先去掉对真输入边缘奇异的部分即可取行。允许首末两端对调。

读出 $I=I(X,J)$，取值数至多 $m<\infty$，分箱可依赖格距。仍以 $X$ 为输出，**输入改为 $(S,I)$，本圈仍只给 $J$**。则 (1) 对新行成立，常数另外只依赖 $m$。确实，令 $B_{ji}=\{x:I(x,j)=i\}$、$u_{ji}(s)=K_j(s,B_{ji})$。新行及其近似分别取
$$
     \widetilde K_j(s,i,dx)
          =\frac{\mathbf1_{B_{ji}}(x)K_j(s,dx)}{u_{ji}(s)},\qquad
     \widetilde K_j^{(k)}(s,i,dx)
          =\frac{\mathbf1_{B_{ji}}(x)K_j^{(k)}(s,dx)}{u_{ji}(s)}.
$$
零分母时在输入零集上置零。近似行张成空间的维数至多 $mk$，因各乘一份输出分箱指标。新输入律为 $\lambda_j(ds)u_{ji}(s)$，故平均误差中的分母精确抵消，按 $i$ 求和后至多为原误差。调整 $k$ 得证。

于是对任意 $u>0$，可取只依赖 $J$ 的概率密度 $m_X(x\mid J)$，使
$$
     \boxed{\qquad
         E\left(\frac{p(X\mid J,S,I)}{m_X(X\mid J)}\right)^u
                                                \le C_{m,u}.
          \qquad}                                                  \tag{2}
$$
这里分子按新真行取值。具体令 $p_*=1+u$，
$$
      d_j(x)=\left(\int\sum_i \widetilde K_j(s,i,x)^{p_*}
                              u_{ji}(s)\,\lambda_j(ds)\right)^{1/p_*},
       \qquad D_j=\int d_j(x)\,dx,\qquad m_X(x\mid j)=d_j(x)/D_j .
$$
[先取输入矩的 (5)](../surplus/row.md#先取初始端的矩)给 $E D_J^{p_*}\le C_{m,u}$，这正是 (2)。该论证只需 (1)。将近似行在 $L^1$ 中径向缩入单位球，再以 Auerbach 基对每项秩 $k$ 差估计 $L^1_X(L^{p_*}_{S,I})$ 范数，至多为 $k$ 乘 $L^{p_*}_{S,I}(L^1_X)$ 范数，后者的高次误差由 (1) 给出。对二进秩求和即可。特别分母很小的编号不需单独估计。

## 两端的参考密度

内孔 $D$ 为边长 $r$ 的方片，外孔 $E$ 为同心边长 $R$ 的方框的整个外部，$R\ge 100r$。记 $x,y,z$ 为两孔及余面的真角，$p$ 为真实整面律。取 $J_X$ 为四倍内片与内片之间的方环，$J_Y$ 为外框与其同心半边长框之间的方环。$x$ 用有限 Haar 乘积，$y$ 用真边缘。给定任意至多 $m$ 值的 $I(x,J_X)$，写
$$
         u_i(z)=p(I=i\mid z),\qquad l=(x,y),\qquad
         P_z(dl)=p(dl\mid z).
$$
对任意 $q>0$，存在两端各自的概率密度 $m_X(x\mid J_X),m_Y(y\mid J_Y)$，使
$$
       R_z(l)=\frac{p(x,y\mid z)}
                  {u_{I(l)}(z)m_X(x\mid J_X)m_Y(y\mid J_Y)},
       \qquad
            \boxed{\qquad E_p R_z(l)^q\le C_{m,q}.\qquad}            \tag{3}
$$
常数与两孔比、分箱及充分小格距无关。

对内端用 (2) 取 $u=2q$，输入为四倍片外的一切角和编号，给
$p(x\mid z,y,I)/m_X$ 的该阶矩。对外端按[原来的整补参考](../clock/defect.md#一端是整个外部)以半边长框内的全部角为输入，不加编号，给 $p(y\mid z,x)/m_Y$ 的同阶矩。把后一行的条件减到 $z,I$ 仍保留 $J_Y$，故条件 Jensen 应用于 $1+2q$ 次幂，也给 $p(y\mid z,I)/m_Y$ 的 $2q$ 阶矩。用
$$
           p(x,y\mid z)=u_{I}(z)\,p(y\mid z,I)\,p(x\mid z,y,I)
$$
和 Cauchy 即得 (3)。特别只需把内端的编号放进一次输出分箱，不需要在外端实现同名编号。

## 两份条件样本

记 $Q=p(dz)P_z(dl)P_z(dl')$，在其上设
$$
 \begin{aligned}
      g_z(l)&=u_{I(l)}(z)^{-1/2},&
        w_z(l)&=\sqrt{m_X(x\mid J_X)m_Y(y\mid J_Y)/p(x,y\mid z)},\\
       dQ^{\rm h}&=g_z(l)g_z(l')\,dQ,&
       dQ'&=w_z(l)w_z(l')\,dQ .
 \end{aligned}
$$
均是有限正测度，质量分别至多 $m$ 和一。对任意 $0<\theta<1$，先选 $q$ 充分大，再按 (3) 取参考，则
$$
            \boxed{\qquad
                 Q^{\rm h}(A)\le C_{m,\theta}\,Q'(A)^\theta
                    \quad\text{对所有事件 }A .
                 \qquad}                                          \tag{4}
$$
确实 $g=w\sqrt R$。令 $b=\theta/[2(1-\theta)]$，则 Hölder 的第二因子取 $1/(1-\theta)$ 次幂后至多
$$
  E_Q[g_z(l)g_z(l')(R_z(l)R_z(l'))^b]
       \le m \left(E_p R_z(l)^{4b}\right)^{1/2}.
$$
这里用到给 $z$ 后 $E_{P_z}g_z^2\le m$，第二次 Cauchy 只用两边缘相同。取 $q=4b$ 即可。加权测度 $Q'$ 仍恰为两道局部秩一投影的[同层真空测度 (5)](../clock/defect.md#从两次量子插入到真实重抽)，因为各参考只由本圈控制。给 $z$ 后，$Q^{\rm h}$ 赋给两个编号 $(i,j)$ 的质量为 $\sqrt{u_i(z)u_j(z)}$。
