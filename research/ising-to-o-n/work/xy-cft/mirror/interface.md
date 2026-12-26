# 一道真实交界面上的低能重叠

**格点推导，待复核。** 取[所有低能尺度共用的真空酉](transport.md)的两份横图、直线插值 $A_s$ 和酉 $U_s$，$A=A_0$，$C=A_1$。各强度在 $[0,\beta_\chi]$，每步改动强度绝对值之和 $M\le M_0$，$M_0$ 是任意固定常数。允许删至零，改动位置数不限。记 $P_h=\mathbf1_{1-A\le h}$，$Q_h(s)=\mathbf1_{1-A_s\le h}$，$c_s=\langle\Omega_0,\Omega_s\rangle$，$c=c_1$。

## 结论

存在只依赖 $M_0$ 的 $K$，使 $0<h\le1$ 时
$$
    \boxed{\quad \|P_h(U_s-c_s)P_h\|\le K M h^\eta .\quad}             \tag{1}
$$
并有 $c_s\ge K^{-1}$。在 $a=\Re z\ge3$ 取复幂，零谱处取零，则
$$
 \boxed{\quad
    \|(C^z-c U_1 A^z)P_h\|
       \le K M\big(h^\eta+a^{-\eta}(1+|z|/a)^k\big),
                 \quad}                                             \tag{2}
$$
$k$ 是固定整数。还可将 (2) 中 $P_h$ 换成 $A^w$，$\Re w\ge1$，同时将 $h$ 换成 $1/\Re w$。

这将[单段低能空间](identification.md)的平方根误差补至完整指数，并确定了其中的对应酉。证明中间不要求改动参数与窗口尺度有关系。

## 不同端面上的一步

先在有限自由横图上证明。$M\le M_0$ 时，[段的两个端点](column.md#段的两个端点)中全体改动系数求和只用 $M^2$，所以 $c_s\ge e^{-C M^2}$。对 $j\ge0$ 记
$$
        \gamma_j(s)=c_s^{-1}\langle\Omega_0,A_s^j\dot A_s\Omega_s\rangle .
$$
同一半柱的插值给
$$
        |\gamma_j(s)|\le C M^2(1+j)^{-1-2\eta},
       \qquad \sum_{j\ge0}\gamma_j(s)=\dot c_s/c_s.                 \tag{3}
$$
第一式是第 $j+1$ 步被测点积对另一侧整半柱改变的响应，再乘本步导数系数；由[两组跨腿](column.md#段的两个端点)对半柱求和即得。第二式也可在有限图上由
$\dot\Omega_s=\sum_{j\ge0} A_s^j\dot A_s\Omega_s$ 得到，因为 $\dot A_s\Omega_s\perp\Omega_s$。

给任意固定 $d\ge1$。有
$$
 \|P_h A_s^j(\dot A_s-\gamma_j(s) A_s) Q_{dh}(s)\|
                                      \le K_d M h^{1+\eta}.          \tag{4}
$$
只需小 $h$。令 $l=\lceil 1/h\rceil$，在
$$
   B=A^l A_s^{j+1} A_s^l,\qquad B'=A^l A_s^j\dot A_s A_s^l
$$
上用[同一条带的两副本](column.md#同一条非均匀时间带的两份副本)。高迹时交替铺 $B$ 与 $B^*$，两种端面虽来自不同背景，副本间的整条带仍相同。每个导数步与下一枚至少相距 $2l$，同样的两跨腿行和给
$\|B'\otimes B-B\otimes B'\|\le C M l^{-1-\eta}$。
在第二副本左端取 $\Omega_0$，右端取 $\Omega_s$ 得 $c_s(B'-\gamma_j B)$。两侧各在自己的谱带上撤去留白，得 (4)。此处没有对 $j$ 求和。

## 对真空酉求导

设 $Q=Q_{2h}(s)$。由[光滑窗比较 (1)](transport.md#结论)取在 $[0,1]$ 等于一、在 $[2,\infty)$ 等于零的窗，
$$
                   \|(1-Q)U_s P_h\|\le C M h^\eta.                 \tag{5}
$$
写 $K_s=\dot U_s U_s^*$。在 $Q$ 上，[分开相对能量的谱差商](transport.md#只旋转相对能量分开的块)给
$$
     K_s Q=\sum_{0\le j\le 1/h} A_s^j\dot A_s A_s^{-1-j} Q
                                     +O(M h^\eta).                  \tag{6}
$$
确实，输出 $Q_{8h}(s)$ 内两边分别由低带估计即得此界。其外谱差商有完整几何级数，尾项按 $1-A_s\asymp b\ge 8h$ 的输出带求和，至多
$C M\sum_b b^\eta e^{-c b/h}$，也是所需误差。负幂只在 $Q$ 上使用。

以 $P_h$ 左乘 (6)，逐项用 (4) 换成 $\gamma_j P_h Q$。总误差 $O(M h^\eta)$，因右边的负幂一致有界。再用 (3) 补尾，(5) 和 $\|K_s\|\le C M$ 给
$$
     \partial_s(P_h U_s P_h)
        =(\dot c_s/c_s) P_h U_s P_h + O_{M_0}(M h^\eta).
$$
除以 $c_s$ 后积分即证 (1)。

## 复时间

先有
$$
         \|U_1^* C^z U_1-A^z\|
                  \le C M a^{-\eta}(1+|z|/a)^k .                   \tag{7}
$$
在[输运导数 (4)](transport.md#只旋转相对能量分开的块)的记号下，$D_s=\partial_s(1-A_s)-[K_s,1-A_s]$ 只含能量可比的带。对 $g_z(x)=(1-x)^z$ 取差商作用在 $D_s$ 上。在 $x,y\asymp b$、$b\ll1$ 的带内，先把 $g_z$ 乘一个光滑截断，只在该段的固定倍区间取值。伸缩到单位区间后由 Fourier 积分，差商乘子范数至多
$$
               C b^{-1}(1+|z|b)^3 e^{-c a b}.
$$
具体地，一维函数的 Fourier 变换乘 $|\xi|$ 的绝对积分由零阶和三阶导数的 $L^1$ 范数控制，每个指数的差商用一次 Duhamel 积分。在 $b\asymp1$ 的带上，把 $g_z$ 在 $x>1$ 补零并在远离零处截断，三阶弱导数同样可用，$a\ge3$ 足够。乘以 $C M b^{1+\eta}$ 后求和并沿 $s$ 积分得 (7)，可取 $k=3$。

由 (1)，
$$
           \|A^z(U_1^*-c)P_h\|\le K M(h^\eta+a^{-\eta}).
$$
先取输出能量不超过 $\max(h,1/a)$，再对倍增谱带用 (1) 乘 $e^{-c a b}$。与 (7) 合用得 (2)。其末尾的替换同样是按输入能带倍增求和。若原图为全格自由图，一切结论按[同一真平面的耗尽](ramp.md#在原真自由整数面上)传递；$c_s$ 可用[长段重叠](column.md#结果)先取固定段再取极限。所有常数不依赖所改位置的间距。
