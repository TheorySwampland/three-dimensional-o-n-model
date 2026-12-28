# 一步移动的条件均值消去

**研究推导，待复核。** 沿用[单位荷首态](branch.md)的方柱。这里重数只需在一整时间步上抽取。横向动量零由平稳链的正首态给出，第三方向也自动平移不变。要判断半径一正号，最后只差两份反对称步读数的内积。

## 一步的概率

用层角 Fourier 基，$q,q'$ 为两张总荷一的整数表。在一个整步内的所有原边上取有向重数 $m$。以 $\partial m$ 表逐点净出量，首层为 $q$，末层为 $-q'$，其余为零。每条有向边的参数 $t_e$ 为 $t=\beta_\chi/2$，但首末层内边取 $t/2$。记
$$
         c(m)=\prod_e t_e^{m_e}/m_e!,\qquad
                u(m)=\frac1d\sum_e (w\cdot e)m_e ,
$$
其中 $e$ 在点积内表指向的单位格步。则
$$
          P_\alpha(q,q')=\lambda^{-1}
                    \sum_{m:q\to q'} c(m)e^{i\alpha u(m)/R}.
$$
$\lambda$ 是无偏移转移在全部层空间的首值。$\phi(q)>0$ 为无偏移总荷一单位首向量，$e^{-E_*}$ 是该块在 $P=P_0$ 上的首值。用概率
$$
     \pi(q)=\phi(q)^2,\qquad
     K(q,m,q')=
        \frac{e^{E_*} c(m)\phi(q')}{\lambda\phi(q)}
                                 \quad(m:q\to q') .                  \tag{1}
$$
$K$ 是给定 $q$ 后的概率核，亦以 $K$ 表将 $m$ 求和后的转移。以 $\mathbb E$ 表 $\pi K$ 上的一步期望。将板作时间反射并反转每条箭头得反向表 $\check m$。这将 $q,q'$ 交换且 $c$ 不变。因此链可逆，$u(\check m)=-u(m)$。

取以下反对称读数 $h(m)$。

* $D$ 型取第一轴边总数减第二轴边总数。它们都是跨半层的完整边。
* $F$ 型对每个小方格的两条对角线分别标正负。连接 $(0,y)$ 和 $(1,y+w)$ 的对角线取正，另一条取负。沿每条对角线用两种端点次序，每种各走两条最短格路。对所有这些路求和，每条贡献对角线符号乘路上两条有向边的重数之积。两端层内边使用 (1) 的半权表。

反向时，前一型交换两轴，后一型交换两条对角线并置换路。把 $P_\alpha$ 的每份重数权再乘 $h$ 所得的核记 $H_\alpha$。则在[单位荷本征值支](branch.md#结论)上，
$$
      e^{E(\alpha)}\langle\phi_\alpha,H_\alpha\phi_\alpha\rangle
                       =2t^{l_\tau}d R^2 X_\alpha .                 \tag{2}
$$
这里 $X_\alpha$ 是该文的平直一圈。$D$ 型每条键按两个方向标记给 $2t$ 倍余弦，一步有 $d=2$ 层类。$F$ 型每条路用一条整边和一条半权边，标记后给 $t^2/2$ 倍有向整弦。加两种方向、两种走法，得到 $2t^2$ 倍余弦。平直角下两种走法带相同方向相位。两型的横点和时间整步都平移不变，故可将完整板上的各项换成各自的入射平均。$l_D=1,l_F=2$ 仍表示标记的边数。

## 消去一次条件均值

在 $L^2(\pi K)$ 的实反对称函数上，对 $a(m)$ 置
$$
    b_a(q)=\mathbb E[a\mid q],\qquad
    (1-K)\psi_a=b_a,\qquad \pi(\psi_a)=0,\qquad
              a^\circ=a+\psi_a(q')-\psi_a(q).
$$
可允许 $a$ 同时读两端。方程可解，因为固定 $R$ 时 $K$ 由乘 $\phi$ 与 $e^{E_*}P$ 的总荷一块酉等价，紧且首值单重，$b_a$ 均值为零。所有本页的重数多项式对固定 $R$ 有全部矩，直接用有界的 $\phi$、由 $m$ 确定的两端表和有限条边的阶乘尾即可。

有 $\mathbb E[a^\circ\mid q]=0$，亦有 $\mathbb E[a^\circ\mid q']=0$。故 $a^\circ$ 为 $a$ 在此子空间上的正交投影，记为 $\mathcal P a$。沿平稳链，$a^\circ$ 的各步和为鞅。这里的内积均为普通实概率内积。

有
$$
 \boxed{\qquad
           cR\le\mathbb E[(u^\circ)^2]=R^2 E''(0)\le C R,\qquad
     \mathbb E[h\,u^\circ]=
                2t^{l_\tau}d\,L_X+O(e^{-c'(\log R)^\delta}) .
       \qquad}                                                      \tag{3}
$$
第二式的 $h$ 亦可换成 $h^\circ$，零系数时余项可取 $O(R^{-\eta})$。证明先在固定 $R$ 展开。用 $\langle\phi,\phi'_0\rangle=0$，对本征方程求导，取 Fourier 坐标，得到
$$
                   \phi'_0(q)=\frac iR\,\phi(q)\psi_u(q).
$$
再取一次导数，与 $\phi$ 配对，用 $E'(0)=0$ 得
$$
             R^2 E''(0)=\mathbb E[u^2]+2\mathbb E[u\,\psi_u(q')]
                         =\mathbb E[u\,u^\circ].
$$
最后的等式用反向对称。对 (2) 作一次微分，权本身及两端的导数合起来恰是
$$
       \frac{i}{R}\mathbb E[h\,u^\circ]
                   =2t^{l_\tau}d R^2 X'_0 .
$$
代入[两次微分 (1)](branch.md#结论)即证 (3)。结合[先送时间的极限](passage.md#先送时间长度)，还有
$$
             \lim_{K_0\to\infty} E^\circ Y_\tau
                     = R\,\frac{\mathbb E[h\,u^\circ]}
                                    {\mathbb E[(u^\circ)^2]} .
$$
左边用长宽比 $K_0$ 及两份指定绕数，右边只读一步。

## 对角型的方差差

在 $D$ 型，令 $T_+,T_-$ 分别为所有正向及负向步上的第一轴次数减第二轴次数。一步共有两道半层切口，每道的正向总数都比负向多一。两个 $T$ 在箭头反转并作时间反射后各自反号。有
$$
      h=T_++T_-,\qquad u=(T_+-T_-)/2,
$$
从而
$$
 \boxed{\qquad
      \|\mathcal P T_+\|_2^2-\|\mathcal P T_-\|_2^2
            =8 t L_X+O(e^{-c'(\log R)^\delta}).
        \qquad}                                                     \tag{4}
$$
用[全部错缝同时抽样](holonomy.md#结论)也有对应的精确代数式。若 $T_\pm^{\rm tot}$ 读一整张闭图，$n=R$，则
$$
     \operatorname{Var}(T_+^{\rm tot})-\operatorname{Var}(T_-^{\rm tot})
                              =2R\, E[Y_D B].
$$
这是由 $Y_D=T_+^{\rm tot}+T_-^{\rm tot}$、$2R B=T_+^{\rm tot}-T_-^{\rm tot}$ 和横向反射得到。(4) 改为真实平稳链的一步，在比较之前先各减去梯度。两份非负平方的大小顺序没有从正向多出的两步推出。
